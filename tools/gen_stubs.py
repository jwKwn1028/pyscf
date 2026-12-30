#!/usr/bin/env python
'''Generate type stubs for PySCF from the installed package.

Run it from the environment whose PySCF you want to describe:

    python tools/gen_stubs.py generate                  # draft stubs for every module
    python tools/gen_stubs.py verify                    # compare them with other molecules
    python tools/gen_stubs.py check                     # ruff, ty, basedpyright, stubtest
    python tools/gen_stubs.py promote pyscf.scf.hf      # copy a reviewed module to typings/

Drafts are written to build/stubs-draft/. Only promoted modules reach
typings/pyscf-stubs/, a partial stub package: type checkers read the PySCF source for
every module that is not in it.

Where each piece of information comes from:

    names, signatures   the imported module, so methods made or attached at runtime count
    return types        values recorded while small calculations run
    attribute types     docstrings, then the values left on finished calculations
    parameter types     docstrings, or a bool/str default. Numeric defaults are ignored:
                        dm_last=0 is really an array
    anything uncertain  Incomplete

Corrections go in tools/stub_overrides.toml, never in the generated files. Each value is
one complete stub line:

    ["pyscf.scf.hf"]
    __imports__ = ["import pyscf.gto.mole"]
    level_shift = "def level_shift(s: Incomplete, d: Incomplete, f: Incomplete, factor: float) -> _Array: ..."

    ["pyscf.scf.hf".SCF]
    max_memory = "max_memory: float"

Needs Python 3.12+ on Linux or macOS. Everything runs in one process, one calculation at
a time; set OMP_NUM_THREADS to change the number of threads (default 2).
'''

from __future__ import annotations

import argparse
import ast
import contextlib
import dis
import importlib
import inspect
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
import types
import warnings
from collections import Counter, defaultdict
from collections.abc import Generator, Iterable
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any, Callable, Union

os.environ.setdefault('OMP_NUM_THREADS', '2')  # must be set before numpy is imported

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / 'build' / 'stubs-draft'
DRAFT_PKG = DRAFT / 'pyscf-stubs'
MANIFEST = DRAFT / 'manifest.json'
ALLOWLIST = DRAFT / 'allowlist.txt'
REVIEWED_PKG = ROOT / 'typings' / 'pyscf-stubs'
OVERRIDES = Path(__file__).resolve().with_name('stub_overrides.toml')

PROBE_SECONDS = 120  # limit for one calculation
CALL_SECONDS = 20    # limit for one method called on a finished calculation
MAX_SAMPLES = 50     # return values recorded per function and calculation
MAX_LOST = 20        # lost types printed by check; the report has all of them
MIN_PYTHON = '3.9'   # oldest Python the stubs support, as in typings/pyproject.toml

# What ruff, ty, basedpyright and stubtest print when they ran but checked nothing.
NOTHING_CHECKED = re.compile('no python files found|no source files found|not checking stubs', re.IGNORECASE)

SKIP_DIRS = {'test', 'tests', 'deps', 'examples'}
SKIP_FILES = {'__all__', '__config__', '__main__'}

# Never called on finished objects: they restart work, need a GPU or a file, or print input.
SKIP_CALLS = {'apply', 'build', 'dump_input', 'from_chk', 'kernel', 'reset', 'run', 'set',
              'to_gpu', 'update', 'update_from_chk'}

# Parameters whose default value says little about what they accept.
LOOSE_PARAMS = {'frozen', 'symmetry', 'unit', 'verbose'}

# Classes whose __getattr__ only imports pyscf.__all__ and tries again. All their attributes
# are listed in the stub, so leaving __getattr__ out lets checkers report misspelled names.
CLOSED_CLASSES = {'pyscf.scf.hf.SCF'}

KEEP_DUNDER = {'__init__', '__call__', '__getattr__', '__enter__', '__exit__', '__len__',
               '__iter__', '__next__', '__getitem__', '__setitem__', '__contains__',
               '__add__', '__radd__', '__sub__', '__mul__', '__rmul__', '__matmul__'}

_MISSING: Any = object()
SINK = open(os.devnull, 'w')  # noqa: SIM115  stays open: molecules keep it as their stdout


# ---------------------------------------------------------------------------------------
# Kinds: a small description of an observed value
# ---------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Obj:
    '''An instance of a PySCF class.'''
    cls: type                      # nearest class that can be imported by name
    owner: type | None = None   # type(self), if the value is an instance of type(self)
    same: bool = False             # the value is self


@dataclass(frozen=True)
class Tup:
    items: tuple


Kind = Union[str, Obj, Tup]
UNKNOWN = '?'

SCALARS = [(bool, 'bool'), (np.bool_, 'np.bool_'), (int, 'int'), (np.integer, 'np.integer'),
           (float, 'float'), (np.floating, 'np.floating'), (complex, 'complex'), (str, 'str')]

RENDER = {'bool': 'bool', 'np.bool_': 'np.bool_', 'int': 'int', 'np.integer': 'np.integer[Any]',
          'float': 'float', 'np.floating': 'np.floating[Any]', 'complex': 'complex', 'str': 'str',
          'Array': '_Array', 'list': 'list[Any]', 'dict': 'dict[Any, Any]'}

NUMBERS = ['int', 'float', 'complex']  # each one is accepted where the next is expected

# Kinds that satisfy an annotation, spelled as in RENDER.
ACCEPTS = {text: {kind} for kind, text in RENDER.items()}
ACCEPTS['int'] |= {'bool'}
ACCEPTS['float'] |= {'int', 'bool'}
ACCEPTS['complex'] |= {'float', 'int', 'bool'}


def is_pyscf(cls: type) -> bool:
    return (getattr(cls, '__module__', None) or '').split('.')[0] == 'pyscf'


def is_pyscf_object(value: Any) -> bool:
    return is_pyscf(type(value)) and not isinstance(value, np.ndarray)


def importable(obj: Any) -> bool:
    '''Whether "from obj.__module__ import obj.__name__" gives obj.'''
    module = sys.modules.get(getattr(obj, '__module__', None) or '')
    return module is not None and getattr(module, obj.__name__, None) is obj


@cache
def nearest_public(cls: type) -> type | None:
    '''The first class in the MRO that a stub can name. Classes such as DFRHF are built at
    runtime and cannot be named, but they are still RHF objects.'''
    for base in cls.__mro__:
        if not is_pyscf(base) or base.__name__ == 'StreamObject':
            return None
        if not base.__name__.startswith('_') and importable(base):
            return base
    return None


def kind_of(value: Any, receiver: Any = None, depth: int = 0) -> Kind:
    if value is None:
        return 'None'
    if isinstance(value, np.ndarray):
        return 'Array'
    for cls, name in SCALARS:
        if isinstance(value, cls):
            return name
    if type(value) is tuple:
        if depth > 2 or len(value) > 6:
            return UNKNOWN
        return Tup(tuple(kind_of(v, None, depth + 1) for v in value))
    if type(value) is list:
        return 'list'
    if type(value) is dict:
        return 'dict'
    public = nearest_public(type(value))
    if public is None:
        return UNKNOWN
    if receiver is not None and isinstance(value, type(receiver)):
        return Obj(public, type(receiver), value is receiver)
    return Obj(public)


def common_class(classes: list) -> type | None:
    for base in classes[0].__mro__:
        if all(issubclass(cls, base) for cls in classes):
            return nearest_public(base) if is_pyscf(base) else None
    return None


def annotate(kinds: Iterable[Kind], ref: Callable[[type], str], *, none: str = 'Any',
             allow_self: bool = True) -> str | None:
    '''An annotation that every kind satisfies, or None if there is no useful one.

    A return value that is sometimes None becomes "X | Any". That is still correct, and it
    does not force callers to test for None after every call.
    '''
    found = set(kinds)
    if not found or UNKNOWN in found:
        return None
    rest = found - {'None'}
    if not rest:
        return 'None'
    text = _annotate_values(rest, ref, allow_self)
    if text is not None and 'None' in found:
        text = f'{text} | {none}'
    return text


def _annotate_values(kinds: set, ref: Callable[[type], str], allow_self: bool) -> str | None:
    objs = [k for k in kinds if isinstance(k, Obj)]
    tups = [k for k in kinds if isinstance(k, Tup)]
    if len(objs) == len(kinds):
        owners = {k.owner for k in objs}
        # A new object of type(self) may be a coincidence, as in RHF.to_rhf(). Only trust it
        # when objects of several classes behave the same way.
        if allow_self and None not in owners and (all(k.same for k in objs) or len(owners) > 1):
            return 'Self'
        base = common_class([k.cls for k in objs])
        return ref(base) if base is not None else None
    if len(tups) == len(kinds):
        if len({len(t.items) for t in tups}) != 1:
            return None
        columns = zip(*(t.items for t in tups))
        items = [annotate(set(column), ref, allow_self=False) or 'Incomplete' for column in columns]
        return f"tuple[{', '.join(items)}]" if items else 'tuple[()]'
    if objs or tups:
        return None
    if kinds <= set(NUMBERS):
        return max(kinds, key=NUMBERS.index)
    if len(kinds) == 1:
        return RENDER[next(iter(kinds))]
    if kinds == {'bool', 'np.bool_'}:
        return 'bool | np.bool_'
    return None


def resolve(text: str, module: types.ModuleType) -> type | None:
    '''The class that an annotation written by StubWriter.ref refers to.'''
    if text.startswith('_') and text.endswith('_t'):
        text = text[1:-2]
    owner, _, name = text.rpartition('.')
    obj = getattr(sys.modules.get(owner) if owner else module, name, None)
    return obj if isinstance(obj, type) else None


def satisfies(kind: Kind, node: ast.expr, module: types.ModuleType) -> bool | None:
    '''Whether a value of this kind fits the annotation. None: cannot tell.'''
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
        sides = [satisfies(kind, side, module) for side in (node.left, node.right)]
        return True if True in sides else None if None in sides else False
    text = ast.unparse(node)
    if text in ('Any', 'Incomplete') or kind == UNKNOWN:
        return None
    if text == 'None':
        return kind == 'None'
    if text == 'Self':
        return isinstance(kind, Obj) and kind.owner is not None
    if text in ACCEPTS:
        return kind in ACCEPTS[text]
    if isinstance(node, ast.Subscript) and ast.unparse(node.value) == 'tuple':
        parts = node.slice.elts if isinstance(node.slice, ast.Tuple) else [node.slice]
        if not isinstance(kind, Tup) or len(kind.items) != len(parts):
            return False
        results = [satisfies(k, part, module) for k, part in zip(kind.items, parts)]
        return False if False in results else None if None in results else True
    cls = resolve(text, module)
    if cls is None:
        return None
    return isinstance(kind, Obj) and issubclass(kind.cls, cls)


# ---------------------------------------------------------------------------------------
# Small calculations
# ---------------------------------------------------------------------------------------

@dataclass
class Systems:
    closed: Any     # closed shell
    symmetric: Any  # closed shell with point group symmetry
    open: Any       # one unpaired electron
    small: Any      # small enough for full CI
    cell: Any       # periodic


def make_systems(which: str) -> Systems:
    '''"train" is used to generate, "check" to verify. They share no molecule.'''
    from pyscf import gto
    from pyscf.pbc import gto as pgto

    def mol(atom: str, basis: str, **kwargs: Any) -> Any:
        mol = gto.M(atom=atom, basis=basis, verbose=0, **kwargs)
        mol.stdout = SINK
        return mol

    def cell(atom: str, edge: float) -> Any:
        cell = pgto.M(atom=atom, a=np.eye(3) * edge, basis='gth-szv', pseudo='gth-pade',
                      mesh=[15] * 3, verbose=0)
        cell.stdout = SINK
        return cell

    if which == 'train':
        water = 'O 0 0 0; H 0 .757 .587; H 0 -.757 .587'
        return Systems(closed=mol(water, 'sto-3g'),
                       symmetric=mol(water, 'sto-3g', symmetry=True),
                       open=mol('O 0 0 0; H 0 0 .97', 'sto-3g', spin=1),
                       small=mol('H 0 0 0; H 0 0 .74', '6-31g'),
                       cell=cell('H 0 0 0; H 0 0 .74', 4.))
    return Systems(closed=mol('N 0 0 .1; H 0 .94 -.27; H .81 -.47 -.27; H -.81 -.47 -.27', '6-31g'),
                   symmetric=mol('F 0 0 0; H 0 0 .92', '6-31g', symmetry=True),
                   open=mol('N 0 0 0; O 0 0 1.15', 'sto-3g', spin=1),
                   small=mol('Li 0 0 0; H 0 0 1.6', 'sto-3g'),
                   cell=cell('He 0 0 0; He 0 0 2.', 4.5))


Probes = list  # of (label, function returning a finished object)


def _gto(s: Systems) -> Probes:
    return [('closed shell', lambda: s.closed),
            ('symmetry', lambda: s.symmetric),
            ('open shell', lambda: s.open)]


def _scf(s: Systems) -> Probes:
    from pyscf import scf
    return [('RHF', lambda: scf.RHF(s.closed).run()),
            ('RHF, symmetry', lambda: scf.RHF(s.symmetric).run()),
            ('ROHF', lambda: scf.RHF(s.open).run()),
            ('UHF', lambda: scf.UHF(s.open).run()),
            ('UHF, symmetry', lambda: scf.UHF(s.symmetric).run()),
            ('GHF', lambda: scf.GHF(s.open).run()),
            ('RHF, density fitting', lambda: scf.RHF(s.closed).density_fit().run()),
            ('UHF, density fitting', lambda: scf.UHF(s.open).density_fit().run()),
            ('RHF, newton', lambda: scf.RHF(s.closed).newton().run()),
            ('RHF, sfx2c1e', lambda: scf.RHF(s.closed).sfx2c1e().run())]


def _dft(s: Systems) -> Probes:
    from pyscf import dft

    def run(mf: Any) -> Any:
        mf.grids.level = 0
        return mf.run()

    return [('RKS, PBE', lambda: run(dft.RKS(s.closed, xc='pbe'))),
            ('RKS, B3LYP and symmetry', lambda: run(dft.RKS(s.symmetric, xc='b3lyp'))),
            ('ROKS', lambda: run(dft.RKS(s.open, xc='pbe'))),
            ('UKS', lambda: run(dft.UKS(s.open, xc='b3lyp'))),
            ('RKS, density fitting', lambda: run(dft.RKS(s.closed, xc='pbe').density_fit()))]


def _mp(s: Systems) -> Probes:
    from pyscf import mp, scf
    return [('RMP2', lambda: mp.MP2(scf.RHF(s.closed).run()).run()),
            ('UMP2', lambda: mp.MP2(scf.UHF(s.open).run()).run()),
            ('DF-MP2', lambda: mp.MP2(scf.RHF(s.closed).density_fit().run()).run())]


def _cc(s: Systems) -> Probes:
    from pyscf import cc, scf
    return [('RCCSD', lambda: cc.CCSD(scf.RHF(s.closed).run()).run()),
            ('UCCSD', lambda: cc.CCSD(scf.UHF(s.open).run()).run()),
            ('GCCSD', lambda: cc.CCSD(scf.GHF(s.open).run()).run()),
            ('DF-CCSD', lambda: cc.CCSD(scf.RHF(s.closed).density_fit().run()).run())]


def _ci(s: Systems) -> Probes:
    from pyscf import ci, fci, scf
    return [('RCISD', lambda: ci.CISD(scf.RHF(s.closed).run()).run()),
            ('UCISD', lambda: ci.CISD(scf.UHF(s.open).run()).run()),
            ('FCI', lambda: fci.FCI(scf.RHF(s.small).run()).run())]


def _mcscf(s: Systems) -> Probes:
    from pyscf import mcscf, scf
    return [('CASCI', lambda: mcscf.CASCI(scf.RHF(s.closed).run(), 2, 2).run()),
            ('CASSCF', lambda: mcscf.CASSCF(scf.RHF(s.closed).run(), 2, 2).run()),
            ('CASSCF, symmetry', lambda: mcscf.CASSCF(scf.RHF(s.symmetric).run(), 2, 2).run())]


def _tdscf(s: Systems) -> Probes:
    from pyscf import dft, scf, tdscf
    return [('TDA', lambda: tdscf.TDA(scf.RHF(s.closed).run()).run(nstates=2)),
            ('TDHF', lambda: tdscf.TDHF(scf.RHF(s.closed).run()).run(nstates=2)),
            ('UHF-TDA', lambda: tdscf.TDA(scf.UHF(s.open).run()).run(nstates=2)),
            ('TDDFT', lambda: tdscf.TDDFT(dft.RKS(s.closed, xc='pbe').run()).run(nstates=2))]


def _grad(s: Systems) -> Probes:
    from pyscf import cc, dft, mp, scf
    return [('RHF gradient', lambda: scf.RHF(s.closed).run().nuc_grad_method().run()),
            ('UHF gradient', lambda: scf.UHF(s.open).run().nuc_grad_method().run()),
            ('RKS gradient', lambda: dft.RKS(s.closed, xc='pbe').run().nuc_grad_method().run()),
            ('MP2 gradient', lambda: mp.MP2(scf.RHF(s.closed).run()).run().nuc_grad_method().run()),
            ('CCSD gradient', lambda: cc.CCSD(scf.RHF(s.closed).run()).run().nuc_grad_method().run())]


def _hessian(s: Systems) -> Probes:
    from pyscf import (
        hessian,  # noqa: F401  attaches .Hessian
        scf,
    )
    return [('RHF Hessian', lambda: scf.RHF(s.closed).run().Hessian().run()),
            ('UHF Hessian', lambda: scf.UHF(s.open).run().Hessian().run())]


def _solvent(s: Systems) -> Probes:
    from pyscf import (
        scf,
        solvent,  # noqa: F401  attaches .PCM and .ddCOSMO
    )
    return [('PCM', lambda: scf.RHF(s.closed).PCM().run()),
            ('ddCOSMO', lambda: scf.RHF(s.closed).ddCOSMO().run())]


def _pbc(s: Systems) -> Probes:
    from pyscf.pbc import dft, scf
    return [('Cell', lambda: s.cell),
            ('RHF', lambda: scf.RHF(s.cell).run()),
            ('KRHF', lambda: scf.KRHF(s.cell, s.cell.make_kpts([2, 1, 1])).run()),
            ('KUHF', lambda: scf.KUHF(s.cell, s.cell.make_kpts([2, 1, 1])).run()),
            ('KRKS', lambda: dft.KRKS(s.cell, s.cell.make_kpts([2, 1, 1])).run()),
            ('KRHF, density fitting',
             lambda: scf.KRHF(s.cell, s.cell.make_kpts([2, 1, 1])).density_fit().run())]


FAMILIES: dict[str, Callable[[Systems], Probes]] = {
    'gto': _gto, 'scf': _scf, 'dft': _dft, 'mp': _mp, 'cc': _cc, 'ci': _ci, 'mcscf': _mcscf,
    'tdscf': _tdscf, 'grad': _grad, 'hessian': _hessian, 'solvent': _solvent, 'pbc': _pbc}


# ---------------------------------------------------------------------------------------
# Recording
# ---------------------------------------------------------------------------------------

@contextlib.contextmanager
def time_limit(seconds: float) -> Generator[None]:
    '''Raise TimeoutError in the block. A long call into C code finishes first.'''
    def stop(signum: int, frame: Any) -> None:
        raise TimeoutError(f'took over {seconds} s')

    previous = signal.signal(signal.SIGALRM, stop)
    # The alarm repeats in case the first one is raised where exceptions are swallowed.
    signal.setitimer(signal.ITIMER_REAL, seconds, 1.)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


@contextlib.contextmanager
def quiet() -> Generator[None]:
    with contextlib.redirect_stdout(SINK), contextlib.redirect_stderr(SINK):
        yield


def plain_function(member: Any) -> types.FunctionType | None:
    '''The Python function behind a class member, if there is one.'''
    if isinstance(member, property):
        member = member.fget
    elif isinstance(member, (staticmethod, classmethod)):
        member = member.__func__
    return member if inspect.isfunction(member) else None


def own_code(fn: types.FunctionType) -> types.CodeType | None:
    '''The code object, unless it is shared by many functions (a decorator's wrapper) or
    belongs to a generator, whose return value is not what the caller receives.'''
    code = fn.__code__
    if code.co_name != fn.__name__ or set(code.co_freevars) - {'__class__'}:
        return None
    if code.co_flags & (inspect.CO_GENERATOR | inspect.CO_COROUTINE | inspect.CO_ASYNC_GENERATOR):
        return None
    return code


def returns_only_none(code: types.CodeType) -> bool:
    '''True if the function can end normally and never returns a value. A body that only
    raises does not count: a subclass probably implements it.'''
    found = False
    previous = None
    for ins in dis.get_instructions(code):
        if ins.opname == 'RETURN_CONST':
            value = ins.argval
        elif ins.opname == 'RETURN_VALUE':
            value = previous.argval if previous and previous.opname == 'LOAD_CONST' else _MISSING
        else:
            previous = ins
            continue
        if value is not None:
            return False
        found = True
        previous = ins
    return found


def subclasses(cls: type) -> set:
    found = set()
    todo = [cls]
    while todo:
        for sub in type.__subclasses__(todo.pop()):
            if sub not in found:
                found.add(sub)
                todo.append(sub)
    return found


def needs_arguments(fn: types.FunctionType) -> bool:
    params = list(inspect.signature(fn).parameters.values())[1:]
    return any(p.default is p.empty and p.kind not in (p.VAR_POSITIONAL, p.VAR_KEYWORD)
               for p in params)


class World:
    '''What was observed while the small calculations ran.'''

    def __init__(self, package_dir: Path):
        self.prefix = str(package_dir) + os.sep
        self.seen: dict = defaultdict(set)  # id(code) -> {(kind, type of the first argument)}
        self.codes: dict = {}               # keeps the code objects alive, so ids stay unique
        self.samples: Counter = Counter()
        self.objects: dict = {}             # id -> finished calculation, or part of one
        self.failures: list = []
        self._instances: dict = {}
        self._method_kinds: dict = {}

    # -- collecting

    def observe(self, systems: Systems, families: Iterable[str]) -> None:
        monitoring = sys.monitoring
        tool = monitoring.PROFILER_ID
        event = monitoring.events.PY_RETURN
        monitoring.use_tool_id(tool, 'gen_stubs')
        monitoring.register_callback(tool, event, self._on_return)
        monitoring.set_events(tool, event)
        try:
            for family in families:
                start = time.time()
                probes = FAMILIES[family](systems)
                for label, make in probes:
                    self.samples.clear()
                    monitoring.restart_events()
                    self._probe(f'{family}: {label}', make)
                print(f'  {family}: {len(probes)} calculations, {time.time() - start:.0f} s', flush=True)
        finally:
            monitoring.set_events(tool, 0)
            monitoring.register_callback(tool, event, None)
            monitoring.free_tool_id(tool)

    def _probe(self, label: str, make: Callable[[], Any]) -> None:
        try:
            with quiet(), time_limit(PROBE_SECONDS):
                obj = make()
        except Exception as err:
            self.failures.append(f'{label}: {type(err).__name__}: {err}')
            return
        self._harvest(obj)
        self._exercise(obj)

    def _on_return(self, code: types.CodeType, offset: int, value: Any) -> Any:
        disable = sys.monitoring.DISABLE
        if not (code.co_filename.startswith(self.prefix) or code.co_filename == '<string>'):
            return disable
        key = id(code)
        self.codes[key] = code
        self.samples[key] += 1
        # An exception here would surface inside the calculation.
        try:
            receiver = None
            if code.co_argcount:
                first = sys._getframe(1).f_locals.get(code.co_varnames[0])
                if is_pyscf_object(first):
                    receiver = first
            kind = kind_of(value, receiver)
            self.seen[key].add((kind, None if receiver is None else type(receiver)))
        except Exception:
            self.seen[key].add((UNKNOWN, None))
        return disable if self.samples[key] >= MAX_SAMPLES else None

    def _harvest(self, obj: Any, depth: int = 3) -> None:
        '''Keep obj and the PySCF objects it holds: mf, mf.mol, mf.grids, ...'''
        if id(obj) in self.objects or not is_pyscf_object(obj):
            return
        self.objects[id(obj)] = obj
        if depth:
            for value in list(getattr(obj, '__dict__', {}).values()):
                self._harvest(value, depth - 1)

    def _exercise(self, obj: Any) -> None:
        '''Call the methods that need no arguments, each on a copy of the object.'''
        cls = type(obj)
        for name in dir(cls):
            if name.startswith(('_', 'set_')) or name.endswith('_') or name in SKIP_CALLS:
                continue
            fn = inspect.getattr_static(cls, name, None)
            if not inspect.isfunction(fn) or needs_arguments(fn):
                continue
            # Many methods do not apply to every calculation, so errors are expected.
            with contextlib.suppress(Exception, SystemExit), quiet(), time_limit(CALL_SECONDS):
                getattr(obj.copy(), name)()

    # -- reading

    def instances(self, cls: type) -> list:
        if cls not in self._instances:
            self._instances[cls] = [o for o in self.objects.values() if isinstance(o, cls)]
        return self._instances[cls]

    def function_kinds(self, fn: types.FunctionType) -> set:
        code = own_code(fn)
        if code is None:
            return set()
        if returns_only_none(code):
            return {'None'}
        return {kind for kind, _ in self.seen.get(id(code), ())}

    def method_kinds(self, cls: type, name: str) -> set:
        '''What cls.name returns, for objects of cls and of all its subclasses: a promise
        made on a base class has to hold for the methods that override it.'''
        if (cls, name) in self._method_kinds:
            return self._method_kinds[cls, name]
        kinds = set()
        codes = set()
        silent_none = unobserved = False
        for sub in (cls, *subclasses(cls)):
            fn = plain_function(inspect.getattr_static(sub, name, None))
            code = own_code(fn) if fn is not None else None
            if code is None or id(code) in codes:
                continue
            codes.add(id(code))
            if returns_only_none(code):
                silent_none = True
                continue
            seen = {kind for kind, receiver in self.seen.get(id(code), ())
                    if receiver is None or issubclass(receiver, cls)}
            unobserved = unobserved or not seen
            kinds |= seen
        if silent_none:
            kinds.add('None')
            if unobserved:  # an empty hook that some subclass fills in
                kinds.add(UNKNOWN)
        self._method_kinds[cls, name] = kinds
        return kinds

    def attribute_kinds(self, cls: type, name: str) -> set:
        kinds = set()
        for obj in self.instances(cls):
            value = getattr(obj, '__dict__', {}).get(name, _MISSING)
            if value is _MISSING:
                value = inspect.getattr_static(type(obj), name, _MISSING)
                if value is _MISSING or callable(value) or isinstance(value, property):
                    continue
            kinds.add(kind_of(value))
        return kinds


# ---------------------------------------------------------------------------------------
# Docstrings and source
# ---------------------------------------------------------------------------------------

DOC_TYPES = {'int': 'int', 'float': 'float', 'float or int': 'float', 'int or float': 'float',
             'bool': 'bool', 'boolean': 'bool', 'str': 'str', 'string': 'str', 'ndarray': 'Array',
             '1d ndarray': 'Array', '2d ndarray': 'Array', '1d array': 'Array', '2d array': 'Array'}


def doc_types(doc: str | None) -> dict:
    '''{name: kind} for lines such as "conv_tol : float". The value is None if the line
    describes a type that is not understood, which means "do not guess".'''
    found: dict = {}
    for line in (doc or '').splitlines():
        match = re.match(r'\s*(\w+)\s*:\s*(\S.*)$', line)
        if match is None or match[1] in found:
            continue
        text = match[2].strip(" .'\"").lower()
        if re.match(r'(an? )?(instance|object) of :class:`(\w+\.)*mole`', text):
            found[match[1]] = 'Mole'
        else:
            found[match[1]] = DOC_TYPES.get(text)
    return found


@cache
def class_doc_types(cls: type) -> dict:
    found: dict = {}
    for base in cls.__mro__:
        if is_pyscf(base):
            for name, kind in doc_types(base.__dict__.get('__doc__')).items():
                found.setdefault(name, kind)
    return found


@cache
def class_nodes(module_name: str) -> dict:
    path = getattr(sys.modules.get(module_name), '__file__', None)
    if not path or not path.endswith('.py'):
        return {}
    tree = ast.parse(Path(path).read_text(encoding='utf-8'))
    return {node.name: node for node in tree.body if isinstance(node, ast.ClassDef)}


@cache
def body_names(cls: type) -> frozenset | None:
    '''Names bound in the class body. Other members were attached from outside.'''
    node = class_nodes(cls.__module__).get(cls.__name__)
    if node is None:
        return None
    names = set()
    for item in ast.walk(node):
        if isinstance(item, (ast.FunctionDef, ast.ClassDef)):
            names.add(item.name)
        elif isinstance(item, ast.Name) and isinstance(item.ctx, ast.Store):
            names.add(item.id)
    return frozenset(names)


@cache
def self_attributes(cls: type) -> tuple:
    '''Names assigned as self.name in the methods of the class.'''
    node = class_nodes(cls.__module__).get(cls.__name__)
    names: dict = {}
    for fn in node.body if node is not None else []:
        if not isinstance(fn, ast.FunctionDef) or not fn.args.args:
            continue
        first = fn.args.args[0].arg
        for item in ast.walk(fn):
            if (isinstance(item, ast.Attribute) and isinstance(item.ctx, ast.Store)
                    and isinstance(item.value, ast.Name) and item.value.id == first
                    and not item.attr.startswith('__')):
                names[item.attr] = None
    return tuple(names)


def is_method(member: Any) -> bool:
    return isinstance(member, (property, staticmethod, classmethod)) or inspect.isfunction(member)


@cache
def data_attributes(cls: type) -> tuple:
    '''Attributes, not methods, that the class itself defines.'''
    own = vars(cls)
    names = [n for n, v in own.items() if not n.startswith('__') and not is_method(v)]
    names += [n for n in self_attributes(cls)
              if n not in own and not is_method(inspect.getattr_static(cls, n, None))]
    return tuple(names)


# ---------------------------------------------------------------------------------------
# Writing
# ---------------------------------------------------------------------------------------

class StubWriter:
    '''Writes the stub of one module.'''

    def __init__(self, module: types.ModuleType, world: World, overrides: dict, version: str):
        self.module = module
        self.name = module.__name__
        self.world = world
        self.overrides = overrides
        self.version = version
        self.modules: set = set()       # modules that annotations refer to
        self.reexports: dict = {}       # import line -> None, in order
        self.shadowed: frozenset = frozenset()
        self.type_aliases: set = set()
        self.allowlist: set = set()     # differences from the runtime that are expected
        self.typed = 0
        self.functions = 0

    # -- annotations

    def ref(self, cls: type) -> str:
        if cls.__module__ != self.name:
            self.modules.add(cls.__module__)
            return f'{cls.__module__}.{cls.__name__}'
        if cls.__name__ in self.shadowed:  # a member of the class being written has this name
            self.type_aliases.add(cls.__name__)
            return f'_{cls.__name__}_t'
        return cls.__name__

    def doc_annotation(self, kind: str) -> str:
        if kind == 'Mole':
            # Cell is a MoleBase but not a Mole, and is accepted almost everywhere.
            return self.ref(sys.modules['pyscf.gto.mole'].MoleBase)
        return RENDER[kind]

    def method_returns(self, cls: type, name: str, allow_self: bool = True) -> str | None:
        return annotate(self.world.method_kinds(cls, name), self.ref, allow_self=allow_self)

    def attribute_type(self, cls: type, name: str) -> str | None:
        kinds = self.world.attribute_kinds(cls, name)
        default = inspect.getattr_static(cls, name, _MISSING)
        docs = class_doc_types(cls)
        if name in docs:
            if docs[name] is None:
                return None
            text = self.doc_annotation(docs[name])
            if default is None or 'None' in kinds:
                text += ' | None'
            node = ast.parse(text, mode='eval').body
            contradicted = any(satisfies(kind, node, self.module) is False for kind in kinds)
            return None if contradicted else text
        # An option set to 0 or True often accepts more than numbers of that type.
        if default is not _MISSING and kinds & {'int', 'bool', 'np.integer', 'np.bool_'}:
            return None
        text = annotate(kinds, self.ref, none='None')
        return None if text == 'None' else text

    def parameters(self, fn: types.FunctionType, implicit: str | None = None) -> str:
        parts = [implicit] if implicit else []
        try:
            params = list(inspect.signature(fn).parameters.values())
        except (TypeError, ValueError):
            return ', '.join([*parts, '*args: Any', '**kwargs: Any'])
        if implicit and params and params[0].kind in (params[0].POSITIONAL_ONLY,
                                                      params[0].POSITIONAL_OR_KEYWORD):
            params = params[1:]
        docs = doc_types(fn.__doc__)
        star = False
        for i, p in enumerate(params):
            if p.kind == p.VAR_POSITIONAL:
                parts.append(f'*{p.name}: Any')
                star = True
                continue
            if p.kind == p.VAR_KEYWORD:
                parts.append(f'**{p.name}: Any')
                continue
            if p.kind == p.KEYWORD_ONLY and not star:
                parts.append('*')
                star = True
            text = 'Incomplete'
            if docs.get(p.name):
                text = self.doc_annotation(docs[p.name])
            elif p.name not in docs and p.name not in LOOSE_PARAMS and type(p.default) in (bool, str):
                text = type(p.default).__name__
            if p.default is None:
                text += ' | None'
            parts.append(f'{p.name}: {text}' + ('' if p.default is p.empty else ' = ...'))
            following = params[i + 1].kind if i + 1 < len(params) else None
            if p.kind == p.POSITIONAL_ONLY and following != p.POSITIONAL_ONLY:
                parts.append('/')
        return ', '.join(parts)

    def count(self, returns: str | None) -> str:
        self.functions += 1
        self.typed += returns is not None
        return returns or 'Incomplete'

    # -- classes

    def base(self, cls: type) -> str:
        if cls.__module__ == 'builtins':
            return cls.__name__
        if not importable(cls):
            return 'Incomplete'
        if cls.__module__ == self.name:
            return cls.__name__
        self.modules.add(cls.__module__)
        return f'{cls.__module__}.{cls.__name__}'

    def method(self, cls: type, name: str, member: Any) -> list:
        fn = plain_function(member)
        if fn is None:  # a property without a Python getter
            return ['@property', f'def {name}(self) -> {self.count(None)}: ...']
        static = isinstance(member, staticmethod)
        returns = 'None' if name == '__init__' else self.method_returns(cls, name, not static)
        text = self.count(returns)
        if isinstance(member, property):
            lines = ['@property', f'def {name}(self) -> {text}: ...']
            if member.fset is not None:
                lines += [f'@{name}.setter', f'def {name}(self, value: Incomplete) -> None: ...']
            return lines
        if static:
            return ['@staticmethod', f'def {name}({self.parameters(fn)}) -> {text}: ...']
        if isinstance(member, classmethod):
            return ['@classmethod', f"def {name}({self.parameters(fn, 'cls')}) -> {text}: ..."]
        if fn.__code__.co_argcount and fn.__code__.co_varnames[0] != 'self':
            self.allow(f'{cls.__name__}.{name}')  # a module function reused as a method
        return [f"def {name}({self.parameters(fn, 'self')}) -> {text}: ..."]

    def class_lines(self, cls: type) -> list:
        own = vars(cls)
        self.shadowed = frozenset(own) | frozenset(self_attributes(cls))
        bases = [b for b in cls.__mro__[1:] if is_pyscf(b)]
        written_in_body = body_names(cls)
        members: dict = {}

        # Attributes. An inherited one is repeated only where this class can say more.
        inherited = {n: b for b in reversed(bases) for n in data_attributes(b)}
        for name in dict.fromkeys([*data_attributes(cls), *inherited]):
            text = self.attribute_type(cls, name)
            if name in inherited and name not in own:
                if text is None or self.attribute_type(inherited[name], name) is not None:
                    continue
            members[name] = [f"{name}: {text or 'Incomplete'}"]

        for name, member in own.items():
            if not is_method(member) or (name.startswith('__') and name not in KEEP_DUNDER):
                continue
            if name == '__getattr__' and f'{self.name}.{cls.__name__}' in CLOSED_CLASSES:
                continue
            members[name] = self.method(cls, name, member)
            if written_in_body is not None and name not in written_in_body:
                self.allow(f'{cls.__name__}.{name}')  # attached by another module

        # Inherited methods whose type depends on the subclass, such as make_rdm1.
        if self.world.instances(cls):
            for base in bases:
                for name, member in vars(base).items():
                    if name in members or name in own or name.startswith('__') or not is_method(member):
                        continue
                    static = isinstance(member, staticmethod)
                    if (self.method_returns(cls, name, not static) is not None
                            and self.method_returns(base, name, not static) is None):
                        members[name] = self.method(cls, name, member)

        for name, line in self.overrides.get(cls.__name__, {}).items():
            if name == '__delete__' and isinstance(line, list):
                for dname in line:
                    members.pop(dname, None)
                continue
            if isinstance(line, str):
                members[name] = line.splitlines()

        self.shadowed = frozenset()
        names = ', '.join(self.base(b) for b in cls.__bases__ if b is not object)
        head = f'class {cls.__name__}({names}):' if names else f'class {cls.__name__}:'
        body = [f'    {line}' for lines in members.values() for line in lines]
        return ['', head, *(body or ['    ...'])]

    # -- the module

    def allow(self, name: str) -> None:
        self.allowlist.add(re.escape(f'{self.name}.{name}'))

    def reexport(self, module: str, target: str, name: str) -> list:
        '''"import X as X" is how a stub marks a name as public. Another name needs a detour.'''
        if target == name:
            self.reexports[f'from {module} import {name} as {name}'] = None
            return []
        hidden = f'_{target}_{name}'
        self.allow(hidden)
        self.reexports[f'from {module} import {target} as {hidden}'] = None
        return [f'{name} = {hidden}']

    def module_member(self, name: str, value: Any) -> list:
        if isinstance(value, types.ModuleType):
            if value.__name__.startswith('pyscf.'):
                parent, _, child = value.__name__.rpartition('.')
                return self.reexport(parent, child, name)
            return []
        if inspect.isclass(value) or inspect.isfunction(value):
            if value.__module__ == self.name:
                original = value.__name__
                if original != name and getattr(self.module, original, None) is value:
                    return [f'{name} = {original}']
                if inspect.isfunction(value):
                    returns = annotate(self.world.function_kinds(value), self.ref, allow_self=False)
                    return [f'def {name}({self.parameters(value)}) -> {self.count(returns)}: ...']
                return self.class_lines(value) if original == name else [f'{name}: Incomplete']
            if (value.__module__ or '').split('.')[0] != 'pyscf':
                return []  # numpy, scipy, the standard library
            if importable(value):
                return self.reexport(value.__module__, value.__name__, name)
            return [f'{name}: Incomplete']
        if type(value) in (bool, int, float, str):
            return [f'{name}: {type(value).__name__}']
        if isinstance(value, np.ndarray):
            return [f'{name}: _Array']
        if inspect.isbuiltin(value) or isinstance(value, np.ufunc) or type(value).__module__ == '__future__':
            return []
        return [f'{name}: Incomplete']

    def render(self) -> str:
        simple: list = []
        classes: list = []
        overrides = {k: v for k, v in self.overrides.items() if isinstance(v, str)}
        delete_names = set(self.overrides.get('__delete__', []))
        for name, value in list(vars(self.module).items()):
            if name in overrides or name in delete_names or (name.startswith('__') and name not in ('__getattr__', '__version__')):
                continue
            lines = self.module_member(name, value)
            (classes if lines and lines[0] == '' else simple).extend(lines)
        for ov in overrides.values():
            simple.extend(ov.splitlines())

        aliases = [f'_{name}_t: TypeAlias = {name}' for name in sorted(self.type_aliases)]
        for name in self.type_aliases:
            self.allow(f'_{name}_t')
        body = '\n'.join([*simple, *classes, *aliases])
        prefix_aliases = []
        if re.search(r'\b_Array\b', body):
            prefix_aliases.append('_Array: TypeAlias = NDArray[Any]')
            self.allow('_Array')
        if re.search(r'\b_ArrayLike\b', body):
            prefix_aliases.append('_ArrayLike: TypeAlias = ArrayLike')
            self.allow('_ArrayLike')
        if prefix_aliases:
            body = '\n'.join(prefix_aliases) + '\n\n' + body

        def used(pattern: str) -> bool:
            return re.search(pattern, body) is not None

        typing_names = [
            n for n in ('Any', 'Callable', 'Iterator', 'Literal', 'NoReturn', 'Sequence', 'TypeVar', 'overload')
            if used(rf'\b{n}\b')
        ]
        typing_extensions = [n for n in ('Self', 'TypeAlias') if used(rf'\b{n}\b')]
        np_typing = [n for n in ('ArrayLike', 'NDArray') if used(rf'\b{n}\b')]
        imports = [line for line, wanted in [
            (f"from typing import {', '.join(typing_names)}", bool(typing_names)),
            ('import numpy as np', used(r'\bnp\.')),
            ('from _typeshed import Incomplete', used(r'\bIncomplete\b')),
            (f"from numpy.typing import {', '.join(np_typing)}", bool(np_typing)),
            (f"from typing_extensions import {', '.join(typing_extensions)}", bool(typing_extensions)),
        ] if wanted]
        imports += [f'import {m}' for m in sorted(self.modules) if used(rf'\b{re.escape(m)}\.\w')]
        imports += self.overrides.get('__imports__', [])
        header = [f'# Generated by tools/gen_stubs.py from PySCF {self.version}. Do not edit:',
                  '# put corrections in tools/stub_overrides.toml and generate again.', '']
        text = '\n'.join([*header, *imports, '', *self.reexports, '', body]) + '\n'
        ast.parse(text)
        return text


# ---------------------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------------------

def load_pyscf() -> tuple[Path, str]:
    if sys.version_info < (3, 12):
        sys.exit('gen_stubs.py needs Python 3.12 or newer (sys.monitoring).')
    warnings.simplefilter('ignore')
    import pyscf
    import pyscf.__all__  # noqa: F401  attaches CCSD, PCM, ... to the SCF classes
    package_dir = Path(pyscf.__file__).resolve().parent
    print(f'PySCF {pyscf.__version__} from {package_dir}')
    return package_dir, pyscf.__version__


def observe(package_dir: Path, which: str, families: Iterable[str]) -> World:
    '''Run the calculations in a scratch directory.'''
    world = World(package_dir)
    before = os.getcwd()
    with tempfile.TemporaryDirectory() as scratch:
        os.chdir(scratch)
        try:
            print(f'Running the {which} calculations')
            world.observe(make_systems(which), families)
        finally:
            os.chdir(before)
    if world.failures:
        print(f'{len(world.failures)} calculations failed, so their classes have fewer types:')
        for line in world.failures:
            print(f'  {line[:200]}')
    return world


def discover(package_dir: Path) -> dict[str, Path]:
    '''{module name: stub path inside the stub package}'''
    found = {}
    for path in sorted(package_dir.rglob('*.py')):
        rel = path.relative_to(package_dir)
        if SKIP_DIRS & set(rel.parts[:-1]) or rel.stem in SKIP_FILES:
            continue
        parts = rel.parent.parts if rel.stem == '__init__' else rel.with_suffix('').parts
        found['.'.join(('pyscf', *parts))] = rel.with_suffix('.pyi')
    return found


def import_quietly(name: str) -> types.ModuleType:
    with quiet():
        return importlib.import_module(name)


def generate(args: argparse.Namespace) -> int:
    if args.static:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import static_stubs
        out_dir = REVIEWED_PKG if args.typings else (args.out or DRAFT_PKG)
        write_manifest = (out_dir == DRAFT_PKG)
        return static_stubs.generate_static(
            out_dir=out_dir,
            modules=args.modules or None,
            overrides_path=OVERRIDES,
            write_manifest=write_manifest,
        )
    import tomllib
    overrides = tomllib.loads(OVERRIDES.read_text(encoding='utf-8')) if OVERRIDES.exists() else {}
    package_dir, version = load_pyscf()
    available = discover(package_dir)
    unknown = [m for m in args.modules if m not in available]
    if unknown:
        sys.exit(f"No such module: {', '.join(unknown)}")
    wanted = {m: available[m] for m in args.modules} or available

    if DRAFT.exists() and not MANIFEST.exists():
        sys.exit(f'{DRAFT} exists but was not made by this script. Move it away first.')
    world = observe(package_dir, 'train', args.families)
    if DRAFT.exists() and not args.modules:
        shutil.rmtree(DRAFT)
    DRAFT_PKG.mkdir(parents=True, exist_ok=True)
    full = not args.modules or (MANIFEST.exists() and json.loads(MANIFEST.read_text())['full'])
    MANIFEST.write_text(json.dumps({'version': version, 'full': full}) + '\n')
    (DRAFT_PKG / 'py.typed').write_text('partial\n')

    # Modules that PySCF loads itself come first: importing an experimental module may
    # replace methods of the common classes.
    order = sorted(wanted, key=lambda name: name not in sys.modules)
    failed = []
    functions = typed = 0
    allow = set(ALLOWLIST.read_text().split()) if ALLOWLIST.exists() else set()
    for name in order:
        try:
            writer = StubWriter(import_quietly(name), world, overrides.get(name, {}), version)
            text = writer.render()
        except (Exception, SystemExit) as err:
            failed.append(f'{name}: {type(err).__name__}: {err}')
            continue
        path = DRAFT_PKG / wanted[name]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        allow |= writer.allowlist
        functions += writer.functions
        typed += writer.typed
    ALLOWLIST.write_text('\n'.join(sorted(allow)) + '\n')

    print(f'Wrote {len(order) - len(failed)} stubs to {DRAFT_PKG}')
    print(f'{typed} of {functions} functions have a return type; the rest are Incomplete')
    if failed:
        print(f'{len(failed)} modules have no stub:')
        for line in failed:
            print(f'  {line[:200]}')
    return 0


def draft_modules() -> dict[str, Path]:
    if not MANIFEST.exists():
        sys.exit('No draft stubs. Run "generate" first.')
    found = {}
    for path in sorted(DRAFT_PKG.rglob('*.pyi')):
        rel = path.relative_to(DRAFT_PKG)
        parts = rel.parent.parts if rel.stem == '__init__' else rel.with_suffix('').parts
        found['.'.join(('pyscf', *parts))] = path
    return found


def verify(args: argparse.Namespace) -> int:
    '''Compare the stubs, overrides included, with calculations that did not make them.'''
    stubs = draft_modules()
    package_dir, version = load_pyscf()
    made_from = json.loads(MANIFEST.read_text())['version']
    if made_from != version:
        sys.exit(f'The draft describes PySCF {made_from}, not {version}. Generate it again.')
    world = observe(package_dir, 'check', args.families)

    checked = 0
    wrong = []

    def compare(where: str, annotation: ast.expr, kinds: Iterable[Kind], module: types.ModuleType) -> None:
        nonlocal checked
        results = {kind: satisfies(kind, annotation, module) for kind in kinds}
        if any(r is not None for r in results.values()):
            checked += 1
        bad = [kind for kind, result in results.items() if result is False]
        if bad:
            got = ', '.join(sorted({k if isinstance(k, str) else str(k) for k in bad}))
            wrong.append(f'{where}: {ast.unparse(annotation)}, but got {got}')

    def is_setter(node: ast.FunctionDef) -> bool:
        return any(isinstance(d, ast.Attribute) and d.attr == 'setter' for d in node.decorator_list)

    for name, path in sorted(stubs.items(), key=lambda item: item[0] not in sys.modules):
        try:
            module = import_quietly(name)
        except (Exception, SystemExit) as err:
            wrong.append(f'{name}: cannot be imported: {err}')
            continue
        for node in ast.parse(path.read_text(encoding='utf-8')).body:
            if isinstance(node, ast.FunctionDef) and node.returns is not None:
                fn = getattr(module, node.name, None)
                if inspect.isfunction(fn):
                    compare(f'{name}.{node.name}()', node.returns, world.function_kinds(fn), module)
            elif isinstance(node, ast.ClassDef):
                cls = getattr(module, node.name, None)
                if not isinstance(cls, type):
                    continue
                for item in node.body:
                    if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                        attr = item.target.id
                        compare(f'{name}.{node.name}.{attr}', item.annotation,
                                world.attribute_kinds(cls, attr), module)
                    elif (isinstance(item, ast.FunctionDef) and item.returns is not None
                          and item.name != '__init__' and not is_setter(item)):
                        compare(f'{name}.{node.name}.{item.name}()', item.returns,
                                world.method_kinds(cls, item.name), module)

    print(f'{checked} types checked, {len(wrong)} wrong')
    for line in wrong:
        print(f'  {line[:240]}')
    return 1 if wrong else 0


def stub_annotations(source: str) -> dict:
    '''{(name, n): annotation} for each return value, parameter and attribute of a stub.
    n tells apart definitions that share a name: overloads and property setters.'''
    found = {}
    count = Counter()

    def walk(body: list, prefix: str) -> None:
        for node in body:
            if isinstance(node, ast.ClassDef):
                walk(node.body, f'{prefix}{node.name}.')
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                found[prefix + node.target.id, 0] = ast.unparse(node.annotation)
            elif isinstance(node, ast.FunctionDef):
                name = prefix + node.name
                n = count[name]
                count[name] += 1
                if node.returns is not None:
                    found[f'{name}()', n] = ast.unparse(node.returns)
                a = node.args
                for arg in [*a.posonlyargs, *a.args, a.vararg, *a.kwonlyargs, a.kwarg]:
                    if arg is not None and arg.annotation is not None:
                        found[f'{name}({arg.arg})', n] = ast.unparse(arg.annotation)

    walk(ast.parse(source).body, '')
    return found


def lost_types(old: str, new: str) -> list[str]:
    '''The types that are less complete in the new version of a stub. Names that are gone
    do not count: PySCF removed them.'''
    after = stub_annotations(new)
    lost = []
    for key, before in stub_annotations(old).items():
        now = after.get(key, before)
        if now.count('Incomplete') > before.count('Incomplete') or before != now == 'Incomplete':
            lost.append(f'{key[0]}: {before} -> {now}')
    return lost


def compare_with_commit(stub_pkg: Path, report: Path, repo: Path = ROOT) -> None:
    '''Warn about types that the last committed stubs had and these do not. The checkers
    accept Incomplete everywhere, so they cannot notice.'''
    where = REVIEWED_PKG.relative_to(ROOT).as_posix()
    archive = subprocess.run(['git', 'archive', '--format=tar', f'HEAD:{where}'], cwd=repo,
                             capture_output=True, check=False)
    if archive.returncode != 0:
        print('lost types: skipped (no committed stubs to compare with)')
        return
    lost = []
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tar:
        for member in tar:
            path = stub_pkg / member.name
            file = tar.extractfile(member)  # None for a directory
            if file is not None and path.suffix == '.pyi' and path.exists():
                changes = lost_types(file.read().decode(), path.read_text(encoding='utf-8'))
                lost += [f'{member.name}: {line}' for line in changes]
    report.write_text(''.join(f'{line}\n' for line in lost), encoding='utf-8')
    if not lost:
        print('lost types: none since the last commit')
        return
    print(f'lost types: WARNING, {len(lost)} types are less complete than in the last commit, see {report}')
    for line in lost[:MAX_LOST]:
        print(f'  {line[:200]}')
    if len(lost) > MAX_LOST:
        print(f'  ... and {len(lost) - MAX_LOST} more')


def run_tool(label: str, command: list, report: Path, cwd: Path) -> bool:
    '''Run one checker and save its report. Returns False if it ran without checking the
    stubs. ty and ruff call that a success.'''
    if shutil.which(command[0]) is None:
        print(f'{label}: {command[0]} not found, skipped')
        return True
    start = time.time()
    result = subprocess.run(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, check=False)
    report.write_text(result.stdout, encoding='utf-8')
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    print(f'{label}: exit code {result.returncode}, {len(lines)} lines of output, '
          f'{time.time() - start:.0f} s, see {report}')
    for line in lines[-1:]:
        print(f'  {line[:200]}')
    # 0 and 1 mean "no findings" and "findings"; anything else is a bad setup or a crash.
    if result.returncode not in (0, 1) or NOTHING_CHECKED.search(result.stdout):
        print(f'  FAILED: {label} did not check the stubs')
        return False
    return True


def check(args: argparse.Namespace) -> int:
    '''Run the type checkers on the stubs. They report; nothing is changed. The exit code
    is 1 only if a checker did not do its job: findings are expected, and so are lost types
    now and then, when PySCF itself changes.'''
    if args.typings:
        stub_pkg = REVIEWED_PKG
        work_root = DRAFT
    elif args.dir:
        stub_pkg = Path(args.dir).resolve()
        work_root = DRAFT
    else:
        draft_modules()
        if not json.loads(MANIFEST.read_text())['full']:
            sys.exit('The checkers need stubs for the whole package. Run "generate" without --modules.')
        stub_pkg = DRAFT_PKG
        work_root = DRAFT
    if not any(stub_pkg.rglob('*.pyi')):
        sys.exit(f'No stubs found in {stub_pkg}. Run "generate" first.')
    work_root.mkdir(parents=True, exist_ok=True)
    reports = work_root / 'reports'
    reports.mkdir(exist_ok=True)

    checked = [run_tool('ruff', ['ruff', 'check', '--isolated', '--select', 'F,PYI',
                                 '--output-format', 'concise', str(stub_pkg)],
                        reports / 'ruff.txt', work_root)]

    # ty and basedpyright treat a *-stubs directory as an overlay rather than as files to
    # check, so give them the same files in a directory called pyscf.
    lint = work_root / 'lint'
    if lint.exists():
        shutil.rmtree(lint)
    shutil.copytree(stub_pkg, lint / 'pyscf')
    # Each gets its own config, so that the result does not depend on the ones in the repo
    # root. Without a version, they would assume that of the Python running this script.
    (lint / 'ty.toml').write_text(f'[environment]\npython-version = "{MIN_PYTHON}"\n')
    checked.append(run_tool('ty', ['ty', 'check', '--project', str(lint), '--python', sys.prefix,
                                   '--output-format', 'concise', 'pyscf'], reports / 'ty.txt', lint))
    config = lint / 'pyrightconfig.json'
    config.write_text(json.dumps({'include': ['pyscf'], 'typeCheckingMode': 'standard',
                                  'pythonVersion': MIN_PYTHON}))
    checked.append(run_tool('basedpyright', ['basedpyright', '-p', str(config), '--pythonpath', sys.executable],
                            reports / 'basedpyright.txt', lint))
    compare_with_commit(stub_pkg, reports / 'lost_types.txt')

    if args.skip_stubtest or not ALLOWLIST.exists():
        print('stubtest: skipped (no runtime pyscf/allowlist)')
        return 0 if all(checked) else 1
    # mypy only accepts a partial stub package that is installed, so install it in a
    # throwaway environment that can see the packages of this one.
    venv = work_root / 'venv'
    if venv.exists():
        shutil.rmtree(venv)
    subprocess.run([sys.executable, '-m', 'venv', '--without-pip', '--system-site-packages', str(venv)],
                   check=True)
    python = venv / 'bin' / 'python'
    site = subprocess.run([str(python), '-c', 'import sysconfig; print(sysconfig.get_path("purelib"))'],
                          stdout=subprocess.PIPE, text=True, check=True).stdout.strip()
    shutil.copytree(stub_pkg, Path(site) / 'pyscf-stubs')
    # Errors inside the stubs were reported above. Here they would stop the comparison.
    config = work_root / 'mypy.ini'
    config.write_text('[mypy]\nfollow_untyped_imports = True\n\n'
                      '[mypy-pyscf.*]\nfollow_untyped_imports = True\nignore_errors = True\n')
    checked.append(run_tool('stubtest', [str(python), '-m', 'mypy.stubtest', 'pyscf', '--concise',
                                         '--ignore-missing-stub', '--ignore-unused-allowlist',
                                         '--allowlist', str(ALLOWLIST), '--mypy-config-file', str(config)],
                            reports / 'stubtest.txt', work_root))
    return 0 if all(checked) else 1


def promote(args: argparse.Namespace) -> int:
    '''Copy reviewed modules into the stub package that type checkers use.'''
    stubs = draft_modules()
    missing = [m for m in args.modules if m not in stubs]
    if missing:
        sys.exit(f"No draft stub for: {', '.join(missing)}")
    for name in args.modules:
        target = REVIEWED_PKG / stubs[name].relative_to(DRAFT_PKG)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(stubs[name], target)
        print(f'{name} -> {target}')
    (REVIEWED_PKG / 'py.typed').write_text('partial\n')
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Generate and check type stubs for PySCF.')
    commands = parser.add_subparsers(required=True, metavar='command')

    families = argparse.ArgumentParser(add_help=False)
    families.add_argument('--families', nargs='+', choices=list(FAMILIES), default=list(FAMILIES),
                          metavar='FAMILY', help=f"calculations to run (default: all of {', '.join(FAMILIES)})")

    command = commands.add_parser('generate', parents=[families], help='write draft stubs')
    command.add_argument('--modules', nargs='+', default=[], metavar='MODULE',
                         help='only these modules, e.g. pyscf.scf.hf (default: all)')
    command.add_argument('--static', action='store_true',
                         help='generate statically from source (AST + docstrings) without importing/running PySCF')
    command.add_argument('--typings', action='store_true',
                         help='write stubs directly to typings/pyscf-stubs instead of build/stubs-draft')
    command.add_argument('--out', type=Path, default=None, metavar='DIR',
                         help='custom output stub directory (with --static)')
    command.set_defaults(run=generate)

    command = commands.add_parser('verify', parents=[families],
                                  help='compare the draft with calculations on other molecules')
    command.set_defaults(run=verify)

    command = commands.add_parser('check', help='run ruff, ty, basedpyright and stubtest on the stubs')
    command.add_argument('--typings', action='store_true', help='check typings/pyscf-stubs')
    command.add_argument('--dir', type=Path, default=None, metavar='DIR', help='check custom stub directory')
    command.add_argument('--skip-stubtest', action='store_true', help='skip mypy.stubtest')
    command.set_defaults(run=check)

    command = commands.add_parser('promote', help='copy reviewed modules to typings/pyscf-stubs')
    command.add_argument('modules', nargs='+', metavar='MODULE')
    command.set_defaults(run=promote)

    args = parser.parse_args()
    sys.argv = sys.argv[:1]  # Mole.build can be configured to read the command line
    return args.run(args)


if __name__ == '__main__':
    sys.exit(main())
