#!/usr/bin/env python
'''Generate type stubs for PySCF statically by reading the source tree (AST + docstrings).

Unlike the runtime mode in tools/gen_stubs.py, this module never imports PySCF, never loads
compiled C libraries, and never executes calculations. It parses the entire pyscf/ source
tree, resolves imports, star-imports, class MROs, and cross-module method attachments
(such as lib.class_as_method, lib.alias, lib.module_method, and SCF.MP2 = ...), infers
parameter/attribute/return types from docstrings and AST dataflow with inter-procedural
call propagation, applies tools/stub_overrides.toml, and emits PEP 484 .pyi stubs.

Usage:
    python3 tools/gen_stubs.py generate --static               # write to build/stubs-draft/pyscf-stubs
    python3 tools/gen_stubs.py generate --static --typings     # write directly to typings/pyscf-stubs
    python3 tools/static_stubs.py --out typings/pyscf-stubs    # standalone invocation
'''

from __future__ import annotations

import argparse
import ast
import json
import keyword
import re
import shutil
import sys
import time
import tomllib
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Union

ROOT = Path(__file__).resolve().parent.parent
PYSCF_DIR = ROOT / 'pyscf'
DRAFT = ROOT / 'build' / 'stubs-draft'
DRAFT_PKG = DRAFT / 'pyscf-stubs'
MANIFEST = DRAFT / 'manifest.json'
REVIEWED_PKG = ROOT / 'typings' / 'pyscf-stubs'
OVERRIDES = Path(__file__).resolve().with_name('stub_overrides.toml')

SKIP_DIRS = {'test', 'tests', 'deps', 'examples'}
SKIP_FILES = {'__all__', '__config__', '__main__'}

LOOSE_PARAMS = {'symmetry', 'unit'}
CLOSED_CLASSES = {'pyscf.scf.hf.SCF'}
KEEP_DUNDER = {
    '__init__', '__call__', '__getattr__', '__enter__', '__exit__', '__len__',
    '__iter__', '__next__', '__getitem__', '__setitem__', '__contains__',
    '__add__', '__radd__', '__sub__', '__mul__', '__rmul__', '__matmul__',
}

# ---------------------------------------------------------------------------------------
# Static type representation (mirrors tools/gen_stubs.py)
# ---------------------------------------------------------------------------------------

ClsKey = tuple[str, str]  # (module_name, class_name)


@dataclass(frozen=True)
class Obj:
    '''An instance of a PySCF class.'''
    cls: ClsKey
    owner: ClsKey | None = None
    same: bool = False


@dataclass(frozen=True)
class Tup:
    items: tuple[Any, ...]


Kind = Union[str, Obj, Tup]
UNKNOWN = '?'

RENDER = {
    'bool': 'bool',
    'int': 'int',
    'float': 'float',
    'complex': 'complex',
    'str': 'str',
    'bytes': 'bytes',
    'Array': '_Array',
    'ArrayLike': '_ArrayLike',
    'list': 'list[Any]',
    'dict': 'dict[Any, Any]',
    'set': 'set[Any]',
    'Callable': 'Callable[..., Any]',
    'int | str': 'int | str',
    'str | dict': 'str | dict[Any, Any]',
    'bool | str': 'bool | str',
    'bool | int': 'bool | int',
    'int | SeqInt': 'int | Sequence[int]',
    'float | SeqFloat': 'float | Sequence[float]',
    'str | SeqStr': 'str | Sequence[str]',
    'SeqInt': 'Sequence[int]',
    'SeqFloat': 'Sequence[float]',
    'SeqStr': 'Sequence[str]',
    'SeqArray': 'Sequence[_Array]',
    'TupInt2': 'tuple[int, int]',
}

NUMBERS = ['int', 'float', 'complex']


def widest_number(kinds: set[Kind]) -> str:
    '''The numeric kind that accepts all the others, e.g. float for {int, float}.'''
    return [n for n in NUMBERS if n in kinds][-1]


DOC_TYPES: dict[str, str] = {
    'int': 'int',
    'integer': 'int',
    'float': 'float',
    'double': 'float',
    'real': 'float',
    'float or int': 'float',
    'int or float': 'float',
    'complex': 'complex',
    'bool': 'bool',
    'boolean': 'bool',
    'logical': 'bool',
    'str': 'str',
    'string': 'str',
    'ndarray': 'Array',
    'numpy.ndarray': 'Array',
    'np.ndarray': 'Array',
    'array': 'Array',
    'double ndarray': 'Array',
    'double array': 'Array',
    'float ndarray': 'Array',
    'float array': 'Array',
    'int ndarray': 'Array',
    'int array': 'Array',
    'integer array': 'Array',
    'complex ndarray': 'Array',
    'complex array': 'Array',
    '1d ndarray': 'Array',
    '2d ndarray': 'Array',
    '3d ndarray': 'Array',
    '4d ndarray': 'Array',
    '1d array': 'Array',
    '2d array': 'Array',
    '3d array': 'Array',
    '4d array': 'Array',
    'double 1d array': 'Array',
    'double 2d array': 'Array',
    'double 3d array': 'Array',
    'double 4d array': 'Array',
    '1d float array': 'Array',
    '2d float array': 'Array',
    '3d float array': 'Array',
    '1d int array': 'Array',
    '2d int array': 'Array',
    '1d complex array': 'Array',
    '2d complex array': 'Array',
    'ndarray or list of ndarrays': 'ArrayLike',
    'ndarray or list': 'ArrayLike',
    '2d array or list of 2d arrays': 'ArrayLike',
    '2d ndarray or list of 2d ndarrays': 'ArrayLike',
    'array or list of arrays': 'ArrayLike',
    'int or str': 'int | str',
    'str or int': 'int | str',
    'str or dict': 'str | dict',
    'dict or str': 'str | dict',
    'bool or str': 'bool | str',
    'str or bool': 'bool | str',
    'bool or int': 'bool | int',
    'int or bool': 'bool | int',
    'int or list': 'int | SeqInt',
    'int or list of int': 'int | SeqInt',
    'int or list of ints': 'int | SeqInt',
    'float or list': 'float | SeqFloat',
    'float or list of float': 'float | SeqFloat',
    'float or list of floats': 'float | SeqFloat',
    'str or list': 'str | SeqStr',
    'str or list of str': 'str | SeqStr',
    'str or list of strings': 'str | SeqStr',
    'list of int': 'SeqInt',
    'list of ints': 'SeqInt',
    'tuple of int': 'SeqInt',
    'tuple of ints': 'SeqInt',
    '(int, int)': 'TupInt2',
    '(int,int)': 'TupInt2',
    'list of float': 'SeqFloat',
    'list of floats': 'SeqFloat',
    'list of str': 'SeqStr',
    'list of strings': 'SeqStr',
    'list of ndarray': 'SeqArray',
    'list of ndarrays': 'SeqArray',
    'list of 2d arrays': 'SeqArray',
    'function': 'Callable',
    'callable': 'Callable',
    'dict': 'dict',
    'list': 'list',
}

# Safe PySCF-wide parameter conventions (applied only when docstring gave no type and default does not conflict)
PARAM_INT_NAMES = {
    'hermi', 'norb', 'nroots', 'nstates', 'max_cycle', 'max_space', 'diis_space',
    'diis_start_cycle', 'blksize', 'comp', 'lmax', 'lebedev_order', 'atm_id', 'bas_id',
    'kshift', 'ncas', 'nvir', 'nao', 'natm', 'nbas', 'nkpts', 'spin', 'deriv',
}
PARAM_FLOAT_NAMES = {
    'max_memory', 'omega', 'tol', 'conv_tol', 'conv_tol_grad', 'conv_tol_normt',
    'tolnormt', 'lindep', 'cutoff', 'threshold', 'direct_scf_tol', 'level_shift',
    'level_shift_factor', 'damp', 'damp_factor', 'precision', 'rcut', 'ke_cutoff',
    'eta', 'sigma', 'weight_tol', 'temperature', 'pressure',
}
PARAM_ARRAYLIKE_NAMES = {
    'dm', 'dms', 'dm0', 'dm_last', 'dm_kpts', 'dm_ao', 'dm_ao_kpts',
    'vhf', 'vhf_last', 'vhf_kpts',
    'mo_coeff', 'mo_coeff_kpts', 'mo_occ', 'mo_occ_kpts', 'mo_energy', 'mo_energy_kpts',
    'h1e', 'h1e_kpts', 's1e', 'fock', 'fock_ao', 'fock_last',
    't1', 't2', 'l1', 'l2', 'r1', 'r2', 'rho', 'coords', 'weights',
    'vector', 'fcivec', 'civec', 'orbsym', 'kconserv',
    'atm', 'bas', 'env', 'ao_loc', 'non0tab', 'diag', 'ci0', 'kpt',
}

# Numpy / scipy / PySCF lib functions that always return ndarray (not scalars)
ARRAY_FUNCS = {
    'zeros', 'zeros_like', 'ones', 'ones_like', 'empty', 'empty_like', 'full', 'full_like',
    'eye', 'identity', 'array', 'asarray', 'asanyarray', 'ascontiguousarray', 'asfortranarray',
    'arange', 'linspace', 'logspace', 'geomspace', 'meshgrid', 'mgrid', 'ogrid', 'indices',
    'matmul', 'tensordot', 'kron', 'outer',
    'hstack', 'vstack', 'dstack', 'column_stack', 'row_stack', 'concatenate', 'stack', 'block',
    'append', 'insert', 'delete', 'pad', 'tile', 'repeat', 'broadcast_to', 'copy',
    'diag', 'diagonal', 'diagflat', 'tri', 'tril', 'triu', 'vander',
    'reshape', 'ravel', 'flatten', 'transpose', 'swapaxes', 'moveaxis', 'rollaxis', 'squeeze',
    'expand_dims', 'flip', 'fliplr', 'flipud', 'roll', 'rot90', 'split', 'array_split',
    'where', 'select', 'cumsum', 'cumprod', 'diff', 'gradient',
    'sort', 'argsort', 'unique', 'nonzero', 'argwhere', 'flatnonzero', 'take', 'put',
    'inv', 'pinv', 'solve', 'lstsq', 'cholesky', 'expm', 'logm', 'sqrtm', 'sinm', 'cosm',
    'block_diag', 'toeplitz', 'circulant', 'hankel', 'orthogonal_procrustes',
    'pack_tril', 'unpack_tril', 'pack_uniq_var', 'unpack_uniq_var', 'direct_sum',
    'transpose_sum', 'heritri2full', 'tag_array', 'hermi_triu', 'cho_solve', 'solve_triangular',
    'fft', 'ifft', 'fftn', 'ifftn', 'rfft', 'irfft', 'fftfreq', 'rfftfreq',
}

# Elementwise ufuncs: return Array only if an input is Array (never turn a scalar into Array)
ELEMENTWISE_FUNCS = {
    'conj', 'conjugate', 'real', 'imag', 'abs', 'fabs', 'absolute', 'angle', 'sqrt', 'cbrt',
    'exp', 'exp2', 'expm1', 'log', 'log10', 'log2', 'log1p', 'sin', 'cos', 'tan', 'arcsin',
    'arccos', 'arctan', 'arctan2', 'sinh', 'cosh', 'tanh', 'clip', 'sign',
    'floor', 'ceil', 'trunc', 'rint', 'around',
}

ARRAY_TUPLE2_FUNCS = {'eigh', 'eig', 'qr', 'lu_factor', 'cho_factor'}
ARRAY_TUPLE3_FUNCS = {'svd', 'lu'}
FLOAT_FUNCS = {'det', 'cond'}
INT_FUNCS = {'count_nonzero', 'argmax', 'argmin', 'ndim', 'size'}
BOOL_FUNCS = {'all', 'any', 'allclose', 'array_equal', 'iscomplexobj', 'isrealobj', 'isfinite'}

ARRAY_METHODS = {
    'copy', 'reshape', 'ravel', 'flatten', 'transpose', 'swapaxes', 'squeeze',
    'conj', 'conjugate', 'astype', 'view', 'clip', 'round', 'cumsum', 'cumprod',
    'diagonal', 'dot', 'repeat', 'take', 'sort',
}
ARRAY_ATTRS = {'T', 'real', 'imag'}

MOLE_ARRAY_METHODS = {
    'intor', 'intor_symmetric', 'intor_asymmetric', 'intor_by_shell', 'intor_cross',
    'eval_gto', 'eval_ao', 'atom_coords', 'atom_charges', 'atom_mass_list',
    'ao_loc', 'ao_loc_nr', 'ao_loc_2c', 'ao_loc_2c_nr', 'bas_coord', 'bas_exp',
    'bas_ctr_coeff', 'get_enuc', 'lattice_vectors', 'reciprocal_vectors',
    'get_uniform_grids', 'gen_uniform_grids', 'make_kpts', 'get_scaled_kpts',
    'get_abs_kpts', 'get_SI', 'Gv', 'get_Gv', 'get_Gv_weights',
}
MOLE_INT_METHODS = {
    'nao', 'nao_nr', 'nao_cart', 'nao_2c', 'natm', 'nbas', 'npgto_nr', 'tot_electrons',
    'atom_charge', 'bas_atom', 'bas_angular', 'bas_nctr', 'bas_nprim', 'bas_kappa',
    'bas_len_spinor', 'bas_len_cart',
}
MOLE_FLOAT_METHODS = {'energy_nuc', 'enuc', 'vol'}
MOLE_STR_METHODS = {'atom_symbol', 'atom_pure_symbol', 'dumps', 'tostring'}
MOLE_BOOL_METHODS = {'has_ecp', 'has_ecp_soc'}


# ---------------------------------------------------------------------------------------
# Parsed AST structures
# ---------------------------------------------------------------------------------------

@dataclass
class ImportRef:
    module: str           # e.g. 'pyscf.scf.hf' or 'numpy'
    name: str | None      # None means the module itself is bound


@dataclass
class FuncInfo:
    module: str
    name: str
    node: ast.FunctionDef | ast.AsyncFunctionDef
    owner_cls: ClsKey | None = None
    is_static: bool = False
    is_classmethod: bool = False
    is_property: bool = False
    has_setter: bool = False
    is_generator: bool = False
    docstring: str | None = None
    doc_ref_expr: ast.expr | None = None  # from @lib.with_doc(expr) or fn.__doc__ = expr
    local_imports: dict[str, ImportRef] = field(default_factory=dict)
    return_kinds: set[Kind] = field(default_factory=set)
    override_seeded: bool = False
    returns_none_only: bool = False
    raise_only: bool = False
    override_sig_params: list[tuple[str, str, bool, str]] | None = None  # optional synthesized sig


@dataclass
class MemberRef:
    '''A class member that is not a plain def in the class body.'''
    kind: str  # 'func', 'alias', 'module_method', 'class_as_method', 'invalid_method', 'attr', 'method_ref'
    source_module: str
    name: str
    expr: ast.expr | None = None
    target_mod: str | None = None
    target_name: str | None = None
    target_cls: ClsKey | None = None
    absences: list[str] | None = None
    attached: bool = False  # True if monkey-patched from outside the class body


@dataclass
class ClassInfo:
    module: str
    name: str
    node: ast.ClassDef
    base_exprs: list[ast.expr]
    docstring: str | None
    methods: dict[str, FuncInfo] = field(default_factory=dict)
    members: dict[str, MemberRef] = field(default_factory=dict)  # aliases, module_methods, attrs, etc.
    class_attrs: dict[str, ast.expr | None] = field(default_factory=dict)
    self_attrs: dict[str, list[ast.expr | None]] = field(default_factory=lambda: defaultdict(list))
    body_names: set[str] = field(default_factory=set)
    resolved_bases: list[ClsKey | str] = field(default_factory=list)  # ClsKey or builtin name or 'Incomplete'
    mro: list[ClsKey] = field(default_factory=list)
    attr_kinds: dict[str, set[Kind]] = field(default_factory=lambda: defaultdict(set))


@dataclass
class MonkeyPatch:
    source_module: str
    target_expr: ast.Attribute
    value_expr: ast.expr


@dataclass
class ModuleInfo:
    name: str
    path: Path
    rel_pyi: Path
    is_pkg: bool
    tree: ast.Module
    imports: dict[str, ImportRef] = field(default_factory=dict)
    star_imports: list[str] = field(default_factory=list)
    functions: dict[str, FuncInfo] = field(default_factory=dict)
    classes: dict[str, ClassInfo] = field(default_factory=dict)
    assignments: dict[str, ast.expr | None] = field(default_factory=dict)
    ann_assignments: dict[str, ast.expr] = field(default_factory=dict)
    member_order: list[str] = field(default_factory=list)
    deleted: set[str] = field(default_factory=set)
    all_names: list[str] | None = None
    monkey_patches: list[MonkeyPatch] = field(default_factory=list)
    doc_assignments: list[tuple[str, ast.expr]] = field(default_factory=list)


# ---------------------------------------------------------------------------------------
# AST helpers
# ---------------------------------------------------------------------------------------

def is_generator_body(node: ast.AST) -> bool:
    '''True if function body yields (excluding nested functions/classes).'''
    stack = list(getattr(node, 'body', []))
    while stack:
        cur = stack.pop()
        if isinstance(cur, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            continue
        if isinstance(cur, (ast.Yield, ast.YieldFrom)):
            return True
        stack.extend(ast.iter_child_nodes(cur))
    return False


def collect_returns(body: list[ast.stmt]) -> list[ast.Return]:
    found: list[ast.Return] = []
    stack: list[ast.AST] = list(body)
    while stack:
        cur = stack.pop()
        if isinstance(cur, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            continue
        if isinstance(cur, ast.Return):
            found.append(cur)
        stack.extend(ast.iter_child_nodes(cur))
    return found


def body_always_terminates(stmts: list[ast.stmt]) -> bool:
    '''Conservative check: True if control flow cannot fall off the end of stmts.'''
    for stmt in stmts:
        if isinstance(stmt, (ast.Return, ast.Raise)):
            return True
        if isinstance(stmt, ast.If):
            if stmt.orelse and body_always_terminates(stmt.body) and body_always_terminates(stmt.orelse):
                return True
        elif isinstance(stmt, ast.Try):
            if (body_always_terminates(stmt.body)
                    and all(body_always_terminates(h.body) for h in stmt.handlers)):
                return True
            if stmt.finalbody and body_always_terminates(stmt.finalbody):
                return True
        elif isinstance(stmt, (ast.With, ast.AsyncWith)):
            if body_always_terminates(stmt.body):
                return True
    return False


def body_only_raises(body: list[ast.stmt]) -> bool:
    '''True if the function has no returns and always raises.'''
    if collect_returns(body):
        return False
    stmts = [s for s in body if not (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant))]
    if not stmts:
        return False
    # Single raise or all paths raise
    def all_raise(block: list[ast.stmt]) -> bool:
        for s in block:
            if isinstance(s, ast.Raise):
                return True
            if isinstance(s, ast.If) and s.orelse and all_raise(s.body) and all_raise(s.orelse):
                return True
        return False
    return all_raise(stmts)


def collect_local_imports(body: list[ast.stmt], module_name: str, is_pkg: bool) -> dict[str, ImportRef]:
    found: dict[str, ImportRef] = {}
    stack: list[ast.AST] = list(body)
    while stack:
        cur = stack.pop()
        if isinstance(cur, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        if isinstance(cur, ast.Import):
            for alias in cur.names:
                if alias.asname:
                    found[alias.asname] = ImportRef(alias.name, None)
                else:
                    top = alias.name.split('.')[0]
                    found[top] = ImportRef(top, None)
        elif isinstance(cur, ast.ImportFrom):
            target_mod = resolve_relative_import(module_name, is_pkg, cur.module, cur.level)
            if target_mod is None:
                continue
            for alias in cur.names:
                if alias.name == '*':
                    continue
                local = alias.asname or alias.name
                found[local] = ImportRef(target_mod, alias.name)
        else:
            stack.extend(ast.iter_child_nodes(cur))
    return found


def resolve_relative_import(module_name: str, is_pkg: bool, mod: str | None, level: int) -> str | None:
    if level == 0:
        return mod
    parts = module_name.split('.')
    if not is_pkg:
        parts = parts[:-1]
    up = level - 1
    if up > len(parts):
        return None
    base = parts[:len(parts) - up] if up else parts
    if mod:
        base = [*base, *mod.split('.')]
    return '.'.join(base) if base else None


def dotted_name(node: ast.expr) -> list[str] | None:
    parts: list[str] = []
    cur: ast.expr = node
    while isinstance(cur, ast.Attribute):
        parts.append(cur.attr)
        cur = cur.value
    if isinstance(cur, ast.Name):
        parts.append(cur.id)
        parts.reverse()
        return parts
    return None


def extract_with_doc_expr(decorators: list[ast.expr]) -> ast.expr | None:
    for dec in decorators:
        if isinstance(dec, ast.Call) and len(dec.args) == 1:
            parts = dotted_name(dec.func)
            if parts and parts[-1] == 'with_doc':
                return dec.args[0]
    return None


def extract_str_literal(node: ast.expr) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def is_main_guard(test: ast.expr) -> bool:
    if (isinstance(test, ast.Compare) and len(test.ops) == 1
            and isinstance(test.ops[0], ast.Eq) and len(test.comparators) == 1):
        left, right = test.left, test.comparators[0]
        if isinstance(left, ast.Name) and left.id == '__name__' and extract_str_literal(right) == '__main__':
            return True
        if isinstance(right, ast.Name) and right.id == '__name__' and extract_str_literal(left) == '__main__':
            return True
    return False


def is_false_guard(test: ast.expr) -> bool:
    return isinstance(test, ast.Constant) and test.value in (False, 0, None)


def doc_types(doc: str | None) -> dict[str, str | None]:
    '''{name: kind} for lines such as "conv_tol : float" or "l (int): ...".
    The value is None if the line describes a type that is not understood.'''
    found: dict[str, str | None] = {}
    if not doc:
        return found
    in_returns = False
    for line in doc.splitlines():
        stripped = line.strip()
        if re.match(r'^(Returns?|Yields?|Examples?|References?|Notes?)\s*:?$', stripped, re.IGNORECASE):
            in_returns = True
            continue
        if re.match(r'^(Args?|Arguments?|Kwargs?|Parameters?|Input\s+Attributes?|Attributes?(\s+for\b[^:]*)?|Saved results)\s*:?$', stripped, re.IGNORECASE):
            in_returns = False
            continue
        if in_returns:
            continue
        # Style 1: "name : type"
        match = re.match(r'\s*(\w+)\s*:\s*(\S.*)$', line)
        if match is not None:
            name, raw = match[1], match[2]
        else:
            # Style 2: "name (type): ..."
            match2 = re.match(r'\s*(\w+)\s*\(([^)]+)\)\s*:?', line)
            if match2 is None:
                continue
            name, raw = match2[1], match2[2]
        if name in found or name in ('Args', 'Kwargs', 'Returns', 'Attributes', 'Examples', 'Note', 'Notes', 'Ref'):
            continue
        text = raw.strip(" .'\"\t").lower()
        # Strip benign ", optional" suffix; preserve union descriptions.
        base_text = re.sub(r',\s*optional\b.*$', '', text).strip()
        # Handle "X or None" / "None or X"
        nullable = False
        m_null = re.match(r'^(.+?)\s+or\s+none$', base_text) or re.match(r'^none\s+or\s+(.+)$', base_text)
        if m_null:
            nullable = True
            base_text = m_null.group(1).strip()

        def _wrap(kind: str | None) -> str | None:
            if kind is None:
                return None
            return f'{kind}?' if nullable else kind

        if re.match(r'(an? )?(instance|object) of :class:`(\w+\.)*mole`', text) or base_text in ('mole', 'gto.mole', 'mole object'):
            found[name] = _wrap('Mole')
        elif re.match(r'(an? )?(instance|object) of :class:`(\w+\.)*cell`', text) or base_text in ('cell', 'pbc.gto.cell', 'cell object'):
            found[name] = _wrap('Cell')
        elif re.match(r'(an? )?(instance|object) of (:class:`(\w+\.)*scf`|scf class)', text) or base_text in ('scf object', 'an scf object'):
            found[name] = _wrap('SCF')
        elif re.match(r'(an? )?(instance|object) of :class:`(\w+\.)*grids`', text) or base_text in ('grids', 'grids object'):
            found[name] = _wrap('Grids')
        elif re.match(r'(an? )?(instance|object) of :class:`(\w+\.)*logger`', text) or base_text in ('logger', 'logger object'):
            found[name] = _wrap('Logger')
        elif re.match(r'^(function|callable)\b', base_text):
            found[name] = _wrap('Callable')
        elif base_text in DOC_TYPES:
            found[name] = _wrap(DOC_TYPES[base_text])
        elif text in DOC_TYPES:
            found[name] = _wrap(DOC_TYPES[text])
        elif re.match(r'^(double |float |int |integer |complex )?(\d+d )?(ndarray|array)\s+(of|with)\s+shape\b', base_text):
            found[name] = _wrap('Array')
        elif re.match(r'^[`(\[\d*, ]+[`)\]]\s*(ndarray|array)(\s+or\s+[`(\[\d*, ]+[`)\]]\s*(ndarray|array))?$', base_text):
            found[name] = _wrap('Array')
        else:
            found[name] = None
    return found


def literal_kind(node: ast.expr | None) -> Kind | None:
    if node is None:
        return None
    if isinstance(node, ast.Constant):
        v = node.value
        if v is None:
            return 'None'
        if isinstance(v, bool):
            return 'bool'
        if isinstance(v, int):
            return 'int'
        if isinstance(v, float):
            return 'float'
        if isinstance(v, complex):
            return 'complex'
        if isinstance(v, str):
            return 'str'
        if isinstance(v, bytes):
            return 'bytes'
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        inner = literal_kind(node.operand)
        if inner in ('int', 'float', 'complex'):
            return inner
    return None


def safe_param_name(name: str) -> str:
    return f'{name}_' if keyword.iskeyword(name) else name


# ---------------------------------------------------------------------------------------
# Whole-codebase Static Analyzer
# ---------------------------------------------------------------------------------------

class StaticPySCF:
    '''Whole-program AST analyzer for the pyscf package.'''

    def __init__(self, package_dir: Path = PYSCF_DIR):
        self.package_dir = package_dir
        self.version = self._read_version()
        self.modules: dict[str, ModuleInfo] = {}
        self.subclasses: dict[ClsKey, set[ClsKey]] = defaultdict(set)
        self._mro_cache: dict[ClsKey, tuple[ClsKey, ...]] = {}
        self._resolve_cache: dict[tuple[str, tuple[str, ...]], tuple[str, str | None] | None] = {}
        self._doc_types_cache: dict[ClsKey, dict[str, str | None]] = {}
        self._data_attrs_cache: dict[ClsKey, tuple[str, ...]] = {}
        self._method_kinds_cache: dict[tuple[ClsKey, str], set[Kind]] = {}
        self._attr_kinds_cache: dict[tuple[ClsKey, str], set[Kind]] = {}
        self._method_resolved_cache: dict[tuple[ClsKey, str], tuple[str, Any] | None] = {}

    def _read_version(self) -> str:
        init = self.package_dir / '__init__.py'
        tree = ast.parse(init.read_text(encoding='utf-8'))
        for stmt in tree.body:
            if isinstance(stmt, ast.Assign):
                for t in stmt.targets:
                    if isinstance(t, ast.Name) and t.id == '__version__':
                        s = extract_str_literal(stmt.value)
                        if s:
                            return s
        return 'unknown'

    # -- Pass 0 & 1: Discover and parse all modules

    def discover_and_parse(self) -> None:
        for path in sorted(self.package_dir.rglob('*.py')):
            rel = path.relative_to(self.package_dir)
            if SKIP_DIRS & set(rel.parts[:-1]) or rel.stem in SKIP_FILES:
                continue
            is_pkg = rel.stem == '__init__'
            parts = rel.parent.parts if is_pkg else rel.with_suffix('').parts
            mod_name = '.'.join(('pyscf', *parts))
            rel_pyi = rel.with_suffix('.pyi')
            try:
                source = path.read_text(encoding='utf-8')
                tree = ast.parse(source, filename=str(path))
            except (UnicodeDecodeError, SyntaxError) as err:
                print(f'  warn: failed to parse {path}: {err}', file=sys.stderr)
                continue
            info = ModuleInfo(mod_name, path, rel_pyi, is_pkg, tree)
            self._index_module(info)
            self.modules[mod_name] = info

    def _record_order(self, info: ModuleInfo, name: str) -> None:
        if name not in info.member_order:
            info.member_order.append(name)

    def _index_module(self, info: ModuleInfo) -> None:
        self._walk_module_stmts(info, info.tree.body)
        # Apply module-level doc assignments (e.g. RHF.__doc__ = hf.RHF.__doc__)
        for target_name, expr in info.doc_assignments:
            if target_name in info.functions:
                info.functions[target_name].doc_ref_expr = expr
            elif target_name in info.classes and info.classes[target_name].docstring is None:
                pass  # handled lazily if needed

    def _walk_module_stmts(self, info: ModuleInfo, stmts: list[ast.stmt]) -> None:
        for stmt in stmts:
            if isinstance(stmt, ast.Import):
                for alias in stmt.names:
                    if alias.asname:
                        info.imports[alias.asname] = ImportRef(alias.name, None)
                        self._record_order(info, alias.asname)
                    else:
                        top = alias.name.split('.')[0]
                        if top not in info.imports:
                            info.imports[top] = ImportRef(top, None)
                            self._record_order(info, top)
            elif isinstance(stmt, ast.ImportFrom):
                target_mod = resolve_relative_import(info.name, info.is_pkg, stmt.module, stmt.level)
                if target_mod is None:
                    continue
                for alias in stmt.names:
                    if alias.name == '*':
                        info.star_imports.append(target_mod)
                    else:
                        local = alias.asname or alias.name
                        info.imports[local] = ImportRef(target_mod, alias.name)
                        self._record_order(info, local)
            elif isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
                fn = self._build_func_info(info.name, info.is_pkg, stmt, owner_cls=None)
                info.functions[stmt.name] = fn
                info.deleted.discard(stmt.name)
                self._record_order(info, stmt.name)
            elif isinstance(stmt, ast.ClassDef):
                cls = self._build_class_info(info.name, info.is_pkg, stmt)
                info.classes[stmt.name] = cls
                info.deleted.discard(stmt.name)
                self._record_order(info, stmt.name)
            elif isinstance(stmt, ast.Assign):
                self._handle_module_assign(info, stmt)
            elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
                name = stmt.target.id
                info.ann_assignments[name] = stmt.annotation
                if stmt.value is not None:
                    info.assignments[name] = stmt.value
                info.deleted.discard(name)
                self._record_order(info, name)
            elif isinstance(stmt, ast.Delete):
                for target in stmt.targets:
                    self._collect_deletes(target, info.deleted)
            elif isinstance(stmt, ast.If):
                if is_main_guard(stmt.test) or is_false_guard(stmt.test):
                    continue
                self._walk_module_stmts(info, stmt.body)
                if stmt.orelse:
                    self._walk_module_stmts(info, stmt.orelse)
            elif isinstance(stmt, ast.Try):
                self._walk_module_stmts(info, stmt.body)
                for handler in stmt.handlers:
                    self._walk_module_stmts(info, handler.body)
                self._walk_module_stmts(info, stmt.orelse)
                self._walk_module_stmts(info, stmt.finalbody)
            elif isinstance(stmt, (ast.With, ast.AsyncWith)):
                self._walk_module_stmts(info, stmt.body)

    def _collect_deletes(self, target: ast.expr, out: set[str]) -> None:
        if isinstance(target, ast.Name):
            out.add(target.id)
        elif isinstance(target, (ast.Tuple, ast.List)):
            for elt in target.elts:
                self._collect_deletes(elt, out)

    def _handle_module_assign(self, info: ModuleInfo, stmt: ast.Assign) -> None:
        val = stmt.value
        for target in stmt.targets:
            if isinstance(target, ast.Name):
                name = target.id
                if name == '__all__' and isinstance(val, (ast.List, ast.Tuple)):
                    strs = [extract_str_literal(e) for e in val.elts]
                    if all(s is not None for s in strs):
                        info.all_names = [s for s in strs if s is not None]
                # Skip self-assignment like PCM = PCM
                if isinstance(val, ast.Name) and val.id == name:
                    continue
                info.assignments[name] = val
                info.deleted.discard(name)
                self._record_order(info, name)
            elif isinstance(target, (ast.Tuple, ast.List)):
                if isinstance(val, (ast.Tuple, ast.List)) and len(val.elts) == len(target.elts):
                    for t_elt, v_elt in zip(target.elts, val.elts):
                        if isinstance(t_elt, ast.Name):
                            info.assignments[t_elt.id] = v_elt
                            info.deleted.discard(t_elt.id)
                            self._record_order(info, t_elt.id)
                else:
                    for t_elt in target.elts:
                        if isinstance(t_elt, ast.Name):
                            info.assignments[t_elt.id] = None
                            info.deleted.discard(t_elt.id)
                            self._record_order(info, t_elt.id)
            elif isinstance(target, ast.Attribute):
                if target.attr == '__doc__' and isinstance(target.value, ast.Name):
                    info.doc_assignments.append((target.value.id, val))
                elif not target.attr.startswith('__') and target.attr not in ('restype', 'argtypes'):
                    info.monkey_patches.append(MonkeyPatch(info.name, target, val))

    def _build_func_info(
        self,
        mod_name: str,
        is_pkg: bool,
        node: ast.FunctionDef | ast.AsyncFunctionDef,
        owner_cls: ClsKey | None,
    ) -> FuncInfo:
        is_static = is_classmethod = is_property = False
        for dec in node.decorator_list:
            parts = dotted_name(dec)
            if parts == ['staticmethod']:
                is_static = True
            elif parts == ['classmethod']:
                is_classmethod = True
            elif parts == ['property'] or (parts and parts[-1] == 'cached_property'):
                is_property = True
        doc = ast.get_docstring(node, clean=False)
        doc_ref = extract_with_doc_expr(node.decorator_list)
        fn = FuncInfo(
            module=mod_name,
            name=node.name,
            node=node,
            owner_cls=owner_cls,
            is_static=is_static,
            is_classmethod=is_classmethod,
            is_property=is_property,
            is_generator=is_generator_body(node),
            docstring=doc,
            doc_ref_expr=doc_ref,
            local_imports=collect_local_imports(node.body, mod_name, is_pkg),
        )
        # Pre-check raise-only and returns-only-None
        if not fn.is_generator:
            rets = collect_returns(node.body)
            if body_only_raises(node.body):
                fn.raise_only = True
            elif all(r.value is None or (isinstance(r.value, ast.Constant) and r.value.value is None) for r in rets):
                # Body has no non-None return and is not raise-only -> returns only None
                fn.returns_none_only = True
        return fn

    def _build_class_info(self, mod_name: str, is_pkg: bool, node: ast.ClassDef) -> ClassInfo:
        cls_key = (mod_name, node.name)
        cls = ClassInfo(
            module=mod_name,
            name=node.name,
            node=node,
            base_exprs=list(node.bases),
            docstring=ast.get_docstring(node, clean=False),
        )
        # Collect all names written in body (mirrors gen_stubs.py body_names)
        for item in ast.walk(node):
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                cls.body_names.add(item.name)
            elif isinstance(item, ast.Name) and isinstance(item.ctx, ast.Store):
                cls.body_names.add(item.id)

        self._walk_class_body(cls, cls_key, is_pkg, node.body)
        return cls

    def _walk_class_body(self, cls: ClassInfo, cls_key: ClsKey, is_pkg: bool, stmts: list[ast.stmt]) -> None:
        for stmt in stmts:
            if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
                # Check property setter/deleter
                is_setter = False
                is_deleter = False
                for dec in stmt.decorator_list:
                    if isinstance(dec, ast.Attribute):
                        if dec.attr == 'setter':
                            is_setter = True
                        elif dec.attr == 'deleter':
                            is_deleter = True
                if is_setter:
                    if stmt.name in cls.methods:
                        cls.methods[stmt.name].has_setter = True
                    continue
                if is_deleter:
                    continue
                fn = self._build_func_info(cls.module, is_pkg, stmt, owner_cls=cls_key)
                cls.methods[stmt.name] = fn
                # Collect self.<attr> = ... assignments inside this method
                self._collect_self_attrs(cls, stmt)
            elif isinstance(stmt, ast.Assign):
                self._handle_class_assign(cls, stmt)
            elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
                name = stmt.target.id
                if not name.startswith('__'):
                    cls.class_attrs[name] = stmt.value
            elif isinstance(stmt, ast.If):
                if is_false_guard(stmt.test):
                    continue
                self._walk_class_body(cls, cls_key, is_pkg, stmt.body)
                if stmt.orelse:
                    self._walk_class_body(cls, cls_key, is_pkg, stmt.orelse)

    def _collect_self_attrs(self, cls: ClassInfo, fn_node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        args = fn_node.args.posonlyargs + fn_node.args.args
        if not args:
            return
        first = args[0].arg
        stack: list[ast.AST] = list(fn_node.body)
        while stack:
            cur = stack.pop()
            if isinstance(cur, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
                continue
            if isinstance(cur, ast.Assign):
                for target in cur.targets:
                    if (isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name)
                            and target.value.id == first and not target.attr.startswith('__')):
                        cls.self_attrs[target.attr].append(cur.value)
                    elif isinstance(target, (ast.Tuple, ast.List)):
                        for idx, elt in enumerate(target.elts):
                            if (isinstance(elt, ast.Attribute) and isinstance(elt.value, ast.Name)
                                    and elt.value.id == first and not elt.attr.startswith('__')):
                                rhs = (cur.value.elts[idx]
                                       if isinstance(cur.value, (ast.Tuple, ast.List))
                                       and len(cur.value.elts) == len(target.elts)
                                       else None)
                                if rhs is not None:
                                    cls.self_attrs[elt.attr].append(rhs)
                                else:
                                    cls.self_attrs[elt.attr].append(None)
            elif isinstance(cur, ast.AnnAssign):
                target = cur.target
                if (isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name)
                        and target.value.id == first and not target.attr.startswith('__')):
                    cls.self_attrs[target.attr].append(cur.value)
            elif isinstance(cur, ast.AugAssign):
                target = cur.target
                if (isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name)
                        and target.value.id == first and not target.attr.startswith('__')):
                    cls.self_attrs[target.attr].append(None)
            else:
                stack.extend(ast.iter_child_nodes(cur))

    def _handle_class_assign(self, cls: ClassInfo, stmt: ast.Assign) -> None:
        val = stmt.value
        for target in stmt.targets:
            if isinstance(target, ast.Name):
                name = target.id
                if name.startswith('__') and name not in KEEP_DUNDER:
                    continue
                if isinstance(val, ast.Name) and val.id == name and (name in cls.methods or name in cls.members):
                    continue
                member = self._classify_member_rhs(cls.module, name, val, attached=False)
                if member is not None:
                    cls.members[name] = member
                elif not name.startswith('__'):
                    cls.class_attrs[name] = val
            elif isinstance(target, (ast.Tuple, ast.List)):
                for t in target.elts:
                    if isinstance(t, ast.Name) and not t.id.startswith('__'):
                        cls.class_attrs[t.id] = None

    def _classify_member_rhs(
        self,
        source_module: str,
        name: str,
        val: ast.expr,
        attached: bool,
    ) -> MemberRef | None:
        '''Classify a class-body or monkey-patch RHS into a method/alias/class_as_method/etc.'''
        if isinstance(val, ast.Call):
            parts = dotted_name(val.func)
            if parts:
                tail = parts[-1]
                if tail == 'class_as_method' and val.args:
                    return MemberRef('class_as_method', source_module, name, expr=val.args[0], attached=attached)
                if tail == 'alias' and val.args:
                    return MemberRef('alias', source_module, name, expr=val.args[0], attached=attached)
                if tail == 'module_method' and val.args:
                    absences = None
                    for kw in val.keywords:
                        if kw.arg == 'absences' and isinstance(kw.value, (ast.List, ast.Tuple)):
                            absences = [s for e in kw.value.elts if (s := extract_str_literal(e)) is not None]
                    if len(val.args) >= 2 and isinstance(val.args[1], (ast.List, ast.Tuple)):
                        absences = [s for e in val.args[1].elts if (s := extract_str_literal(e)) is not None]
                    return MemberRef('module_method', source_module, name, expr=val.args[0],
                                     absences=absences, attached=attached)
                if tail == 'invalid_method':
                    return MemberRef('invalid_method', source_module, name, expr=val, attached=attached)
                if tail == 'staticmethod' and val.args:
                    return MemberRef('staticmethod', source_module, name, expr=val.args[0], attached=attached)
                if tail == 'classmethod' and val.args:
                    return MemberRef('classmethod', source_module, name, expr=val.args[0], attached=attached)
                if tail == 'property' and val.args:
                    return MemberRef('property', source_module, name, expr=val.args[0], attached=attached)
        if isinstance(val, (ast.Name, ast.Attribute)):
            # Could be a reference to a method/function or a class or a constant; resolved in Pass 2
            return MemberRef('expr_ref', source_module, name, expr=val, attached=attached)
        return None

    # -- Pass 2: Resolution (imports, star-imports, MRO, monkey-patches)

    def resolve_all(self) -> None:
        self._expand_star_imports()
        self._resolve_class_bases_and_mros()
        self._apply_monkey_patches()
        self._resolve_class_members()
        self._resolve_doc_refs()

    def _module_public_names(self, mod: ModuleInfo) -> list[str]:
        if mod.all_names is not None:
            return list(mod.all_names)
        names: list[str] = []
        seen: set[str] = set()
        for name in mod.member_order:
            if name.startswith('_') or name in mod.deleted or name in seen:
                continue
            seen.add(name)
            names.append(name)
        return names

    def _expand_star_imports(self) -> None:
        for _ in range(4):
            changed = False
            for mod in self.modules.values():
                for src_name in mod.star_imports:
                    src = self.modules.get(src_name)
                    if src is None:
                        continue
                    for name in self._module_public_names(src):
                        if (name in mod.functions or name in mod.classes
                                or name in mod.assignments or name in mod.imports
                                or name in mod.deleted):
                            continue
                        mod.imports[name] = ImportRef(src_name, name)
                        self._record_order(mod, name)
                        changed = True
            if not changed:
                break
        self._resolve_cache.clear()

    def resolve_symbol(
        self,
        mod_name: str,
        parts: list[str],
        local_imports: dict[str, ImportRef] | None = None,
        depth: int = 0,
    ) -> tuple[str, str | None] | None:
        '''Resolve dotted `parts` in context of `mod_name`.
        Returns (target_module, target_name_or_None_for_module) or None.'''
        if not parts or depth > 12:
            return None
        cache_key = (mod_name, tuple(parts)) if (local_imports is None and depth == 0) else None
        if cache_key is not None and cache_key in self._resolve_cache:
            return self._resolve_cache[cache_key]
        res = self._resolve_symbol_uncached(mod_name, parts, local_imports, depth)
        if cache_key is not None:
            self._resolve_cache[cache_key] = res
        return res

    def _resolve_symbol_uncached(
        self,
        mod_name: str,
        parts: list[str],
        local_imports: dict[str, ImportRef] | None = None,
        depth: int = 0,
    ) -> tuple[str, str | None] | None:
        if not parts or depth > 12:
            return None
        head, *rest = parts
        mod = self.modules.get(mod_name)

        # 1. Local function imports take priority
        if local_imports and head in local_imports:
            ref = local_imports[head]
            if ref.name is None:
                return self._walk_dotted_from_module(ref.module, rest, depth + 1)
            return self._walk_dotted_from_symbol(ref.module, ref.name, rest, depth + 1)

        if mod is None:
            return None

        # 2. Directly defined function or class in mod
        if head in mod.functions or head in mod.classes:
            if not rest:
                return (mod_name, head)
            # Class attribute or nested? Not module symbol unless class member
            return (mod_name, f'{head}.' + '.'.join(rest))

        # 3. Module-level assignment alias (e.g. rhf = hf, RHF = hf.RHF)
        if head in mod.assignments and head not in mod.deleted:
            rhs = mod.assignments[head]
            if rhs is not None:
                rhs_parts = dotted_name(rhs)
                if rhs_parts and rhs_parts != [head]:
                    resolved = self.resolve_symbol(mod_name, rhs_parts, None, depth + 1)
                    if resolved is not None:
                        t_mod, t_name = resolved
                        if not rest:
                            return resolved
                        if t_name is None:
                            return self._walk_dotted_from_module(t_mod, rest, depth + 1)
                        return self._walk_dotted_from_symbol(t_mod, t_name, rest, depth + 1)
            if not rest:
                return (mod_name, head)

        # 4. Module-level import
        if head in mod.imports and head not in mod.deleted:
            ref = mod.imports[head]
            if ref.name is None:
                return self._walk_dotted_from_module(ref.module, rest, depth + 1)
            return self._walk_dotted_from_symbol(ref.module, ref.name, rest, depth + 1)

        # 5. Submodule of current package
        if mod.is_pkg:
            sub = f'{mod_name}.{head}'
            if sub in self.modules:
                return self._walk_dotted_from_module(sub, rest, depth + 1)

        return None

    def _walk_dotted_from_module(self, mod_name: str, rest: list[str], depth: int) -> tuple[str, str | None] | None:
        if not rest:
            return (mod_name, None) if mod_name in self.modules else None
        # Try longest module prefix first (e.g. pyscf.scf.hf)
        for i in range(len(rest), 0, -1):
            candidate = '.'.join([mod_name, *rest[:i]])
            if candidate in self.modules:
                tail = rest[i:]
                if not tail:
                    return (candidate, None)
                return self.resolve_symbol(candidate, tail, None, depth + 1)
        if mod_name in self.modules:
            return self.resolve_symbol(mod_name, rest, None, depth + 1)
        return None

    def _walk_dotted_from_symbol(
        self, mod_name: str, sym_name: str, rest: list[str], depth: int
    ) -> tuple[str, str | None] | None:
        # Check if (mod_name, sym_name) is actually a submodule (e.g. `from pyscf.scf import hf`)
        sub_mod = f'{mod_name}.{sym_name}'
        if sub_mod in self.modules:
            return self._walk_dotted_from_module(sub_mod, rest, depth + 1)
        if mod_name not in self.modules:
            if not rest:
                return (mod_name, sym_name)
            return None
        resolved = self.resolve_symbol(mod_name, [sym_name], None, depth + 1)
        if resolved is None:
            return (mod_name, sym_name) if not rest else None
        t_mod, t_name = resolved
        if not rest:
            return resolved
        if t_name is None:
            return self._walk_dotted_from_module(t_mod, rest, depth + 1)
        return (t_mod, f'{t_name}.' + '.'.join(rest))

    def resolve_class(
        self, mod_name: str, expr: ast.expr, local_imports: dict[str, ImportRef] | None = None
    ) -> ClsKey | None:
        parts = dotted_name(expr)
        if not parts:
            return None
        res = self.resolve_symbol(mod_name, parts, local_imports)
        if res is None or res[1] is None or '.' in res[1]:
            return None
        t_mod, t_name = res
        m = self.modules.get(t_mod)
        if m is not None and t_name in m.classes:
            return (t_mod, t_name)
        return None

    def resolve_func(
        self, mod_name: str, expr: ast.expr, local_imports: dict[str, ImportRef] | None = None
    ) -> tuple[str, str] | None:
        parts = dotted_name(expr)
        if not parts:
            return None
        res = self.resolve_symbol(mod_name, parts, local_imports)
        if res is None or res[1] is None or '.' in res[1]:
            return None
        t_mod, t_name = res
        m = self.modules.get(t_mod)
        if m is not None and t_name in m.functions:
            return (t_mod, t_name)
        return None

    def _resolve_class_bases_and_mros(self) -> None:
        builtins_ok = {
            'object', 'dict', 'list', 'tuple', 'set', 'frozenset', 'int', 'float', 'str', 'bytes',
            'Exception', 'RuntimeError', 'ValueError', 'TypeError', 'KeyError', 'NotImplementedError',
            'AttributeError', 'IndexError', 'UserWarning', 'DeprecationWarning',
        }
        for mod in self.modules.values():
            for cls in mod.classes.values():
                resolved: list[ClsKey | str] = []
                for base_expr in cls.base_exprs:
                    ck = self.resolve_class(mod.name, base_expr)
                    if ck is not None:
                        resolved.append(ck)
                        continue
                    parts = dotted_name(base_expr)
                    if parts and len(parts) == 1 and parts[0] in builtins_ok:
                        resolved.append(parts[0])
                    elif parts == ['numpy', 'ndarray'] or parts == ['np', 'ndarray']:
                        resolved.append('np.ndarray')
                    else:
                        resolved.append('Incomplete')
                cls.resolved_bases = resolved

        # Compute MROs via C3 linearization (fallback to DFS on diamond edge cases)
        for mod in self.modules.values():
            for cls_name in mod.classes:
                key = (mod.name, cls_name)
                mro = self.get_mro(key)
                self.modules[mod.name].classes[cls_name].mro = mro
                for base in mro[1:]:
                    self.subclasses[base].add(key)

    def get_mro(self, cls_key: ClsKey, visiting: frozenset[ClsKey] = frozenset()) -> list[ClsKey]:
        if cls_key in self._mro_cache:
            return list(self._mro_cache[cls_key])
        if cls_key in visiting:
            return [cls_key]
        cls = self.get_class(cls_key)
        if cls is None:
            return [cls_key]
        pyscf_bases = [b for b in cls.resolved_bases if isinstance(b, tuple) and b != cls_key]
        if not pyscf_bases:
            self._mro_cache[cls_key] = (cls_key,)
            return [cls_key]
        next_vis = visiting | {cls_key}
        seqs = [list(self.get_mro(b, next_vis)) for b in pyscf_bases] + [list(pyscf_bases)]
        result = [cls_key]
        # C3 merge
        while True:
            seqs = [s for s in seqs if s]
            if not seqs:
                break
            head = None
            for seq in seqs:
                cand = seq[0]
                if not any(cand in s[1:] for s in seqs):
                    head = cand
                    break
            if head is None:
                # Fallback: pick first remaining head
                head = seqs[0][0]
            if head not in result:
                result.append(head)
            for seq in seqs:
                if seq and seq[0] == head:
                    seq.pop(0)
        self._mro_cache[cls_key] = tuple(result)
        return list(result)

    def get_class(self, cls_key: ClsKey) -> ClassInfo | None:
        mod = self.modules.get(cls_key[0])
        return mod.classes.get(cls_key[1]) if mod is not None else None

    def get_func(self, fn_key: tuple[str, str]) -> FuncInfo | None:
        mod = self.modules.get(fn_key[0])
        return mod.functions.get(fn_key[1]) if mod is not None else None

    def is_subclass(self, sub: ClsKey, base: ClsKey) -> bool:
        return base in self.get_mro(sub)

    def nearest_public(self, cls_key: ClsKey) -> ClsKey | None:
        for base in self.get_mro(cls_key):
            if base[1] == 'StreamObject':
                return None
            if not base[1].startswith('_'):
                return base
        return None

    def common_class(self, classes: list[ClsKey]) -> ClsKey | None:
        if not classes:
            return None
        for base in self.get_mro(classes[0]):
            if all(self.is_subclass(c, base) for c in classes[1:]):
                return self.nearest_public(base)
        return None

    def _apply_monkey_patches(self) -> None:
        # Process core modules before optional/experimental ones so canonical attachments win
        def priority(name: str) -> tuple[int, str]:
            parts = name.split('.')
            if len(parts) >= 2 and parts[1] in ('lib', 'gto', 'scf', 'dft', 'df', 'ao2mo',
                                                'mp', 'cc', 'ci', 'fci', 'mcscf', 'tdscf',
                                                'grad', 'hessian', 'solvent', 'pbc'):
                return (0, name)
            return (1, name)

        for mod_name in sorted(self.modules, key=priority):
            mod = self.modules[mod_name]
            for mp in mod.monkey_patches:
                # Resolve mp.target_expr.value -> must be a PySCF class
                target_cls = self.resolve_class(mod_name, mp.target_expr.value)
                if target_cls is None:
                    continue
                cls = self.get_class(target_cls)
                if cls is None:
                    continue
                attr = mp.target_expr.attr
                # Skip None / NotImplemented disabling patches that would break LSP or advertise disabled methods
                if (isinstance(mp.value_expr, ast.Constant) and mp.value_expr.value is None) or (
                    isinstance(mp.value_expr, ast.Name) and mp.value_expr.id == 'NotImplemented'
                ):
                    continue
                member = self._classify_member_rhs(mod_name, attr, mp.value_expr, attached=True)
                if member is None:
                    continue
                # Do not overwrite an explicit method already defined in the class body unless it is a stub/placeholder
                if attr in cls.methods:
                    existing = cls.methods[attr]
                    if not existing.raise_only and not existing.returns_none_only:
                        continue
                    # Replace placeholder method (like SCF.Gradients raising NotImplementedError or empty body)
                    del cls.methods[attr]
                cls.members[attr] = member

    def _resolve_class_members(self) -> None:
        '''Resolve MemberRef entries (alias, class_as_method, module_method, expr_ref).'''
        for mod in self.modules.values():
            for cls in mod.classes.values():
                to_class_attrs: list[tuple[str, ast.expr | None]] = []
                to_delete: list[str] = []
                for name, mem in list(cls.members.items()):
                    if mem.kind == 'class_as_method' and mem.expr is not None:
                        ck = self.resolve_class(mem.source_module, mem.expr)
                        if ck is not None:
                            mem.target_cls = ck
                        else:
                            # Could be a factory function or class alias
                            fnk = self.resolve_func(mem.source_module, mem.expr)
                            if fnk is not None:
                                mem.kind = 'func_ref'
                                mem.target_mod, mem.target_name = fnk
                    elif mem.kind in ('alias', 'module_method', 'staticmethod', 'classmethod', 'property') and mem.expr is not None:
                        # Might refer to another method on the same class or a module function
                        parts = dotted_name(mem.expr)
                        if parts and len(parts) == 1 and parts[0] in cls.methods:
                            mem.target_mod = cls.module
                            mem.target_name = f'{cls.name}.{parts[0]}'
                        else:
                            fnk = self.resolve_func(mem.source_module, mem.expr)
                            if fnk is not None:
                                mem.target_mod, mem.target_name = fnk
                            elif parts and len(parts) == 1:
                                # Maybe inherited method on a base class
                                for base in cls.mro[1:]:
                                    bcls = self.get_class(base)
                                    if bcls and parts[0] in bcls.methods:
                                        mem.target_mod = base[0]
                                        mem.target_name = f'{base[1]}.{parts[0]}'
                                        break
                    elif mem.kind == 'expr_ref' and mem.expr is not None:
                        parts = dotted_name(mem.expr)
                        # Check class's own methods first (e.g. x2c = x2c1e, update = update_)
                        if parts and len(parts) == 1 and parts[0] in cls.methods:
                            mem.kind = 'method_alias'
                            mem.target_mod = cls.module
                            mem.target_name = f'{cls.name}.{parts[0]}'
                            continue
                        if parts and len(parts) == 1 and parts[0] in cls.members and parts[0] != name:
                            mem.kind = 'member_alias'
                            mem.target_mod = cls.module
                            mem.target_name = parts[0]
                            continue
                        # Check module-level function
                        fnk = self.resolve_func(mem.source_module, mem.expr)
                        if fnk is not None:
                            mem.kind = 'func_ref'
                            mem.target_mod, mem.target_name = fnk
                            continue
                        # Check class reference (class attribute holding a class, e.g. DIIS = diis.SCF_DIIS)
                        ck = self.resolve_class(mem.source_module, mem.expr)
                        if ck is not None:
                            # If monkey-patched as a method (e.g. SCF.Foo = SomeClass)? Rare; usually attribute
                            if mem.attached:
                                mem.kind = 'class_as_method'
                                mem.target_cls = ck
                            else:
                                to_class_attrs.append((name, mem.expr))
                                to_delete.append(name)
                            continue
                        # Check inherited method reference (e.g. Base.foo)
                        if parts and len(parts) >= 2:
                            res = self.resolve_symbol(mem.source_module, parts[:-1])
                            if res and res[1] and '.' not in res[1]:
                                bcls = self.get_class((res[0], res[1]))
                                if bcls and parts[-1] in bcls.methods:
                                    mem.kind = 'method_alias'
                                    mem.target_mod = res[0]
                                    mem.target_name = f'{res[1]}.{parts[-1]}'
                                    continue
                        # Otherwise treat as plain class attribute (unless attached)
                        if not mem.attached:
                            to_class_attrs.append((name, mem.expr))
                            to_delete.append(name)
                        else:
                            to_delete.append(name)
                for k in to_delete:
                    cls.members.pop(k, None)
                for k, expr in to_class_attrs:
                    cls.class_attrs[k] = expr

    def _resolve_doc_refs(self) -> None:
        '''Populate missing docstrings from @lib.with_doc(fn.__doc__) and fn.__doc__ = other.__doc__.'''
        def resolve_doc_expr(mod_name: str, expr: ast.expr) -> str | None:
            if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Add):
                left = resolve_doc_expr(mod_name, expr.left) or ''
                right = resolve_doc_expr(mod_name, expr.right) or ''
                return (left + '\n' + right).strip() or None
            if isinstance(expr, ast.Constant) and isinstance(expr.value, str):
                return expr.value
            if isinstance(expr, ast.Attribute) and expr.attr == '__doc__':
                parts = dotted_name(expr.value)
                if not parts:
                    return None
                res = self.resolve_symbol(mod_name, parts)
                if res is None:
                    return None
                t_mod, t_name = res
                m = self.modules.get(t_mod)
                if m is None or t_name is None:
                    return None
                if '.' in t_name:
                    cname, mname = t_name.split('.', 1)
                    c = m.classes.get(cname)
                    if c and mname in c.methods:
                        return c.methods[mname].docstring
                else:
                    if t_name in m.functions:
                        return m.functions[t_name].docstring
                    if t_name in m.classes:
                        return m.classes[t_name].docstring
            return None

        for mod in self.modules.values():
            for fn in mod.functions.values():
                if fn.doc_ref_expr is not None:
                    doc = resolve_doc_expr(mod.name, fn.doc_ref_expr)
                    if doc:
                        fn.docstring = doc
            for cls in mod.classes.values():
                for fn in cls.methods.values():
                    if fn.doc_ref_expr is not None:
                        doc = resolve_doc_expr(mod.name, fn.doc_ref_expr)
                        if doc:
                            fn.docstring = doc

    # -- Pass 3: Static Type Inference (Override Seeding + Attributes + Inter-procedural Return Propagation)

    def seed_from_overrides(self, overrides: dict[str, Any]) -> None:
        '''Parse verified return annotations from tools/stub_overrides.toml and seed
        FuncInfo.return_kinds BEFORE Pass 3 so low-level wrapper types propagate across
        the entire 718-module call graph.'''
        for mod_name, mod_ov in overrides.items():
            mod = self.modules.get(mod_name)
            if mod is None or not isinstance(mod_ov, dict):
                continue
            for key, val in mod_ov.items():
                if key in ('__imports__', '__delete__'):
                    continue
                if isinstance(val, str):
                    fn = mod.functions.get(key)
                    if fn is not None:
                        ks = self._parse_override_return(val, mod_name, None)
                        if ks:
                            fn.return_kinds = ks
                            fn.override_seeded = True
                elif isinstance(val, dict) and key in mod.classes:
                    cls = mod.classes[key]
                    cls_key = (mod_name, key)
                    for mname, mval in val.items():
                        if mname == '__delete__' or not isinstance(mval, str):
                            continue
                        fn = cls.methods.get(mname)
                        if fn is not None:
                            ks = self._parse_override_return(mval, mod_name, cls_key)
                            if ks:
                                fn.return_kinds = ks
                                fn.override_seeded = True

    def _parse_override_return(self, stub_text: str, mod_name: str, owner_cls: ClsKey | None) -> set[Kind]:
        try:
            tree = ast.parse(stub_text)
        except SyntaxError:
            return set()
        defs = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
        if len(defs) != 1 or defs[0].returns is None:
            return set()
        return self._ann_expr_to_kinds(defs[0].returns, mod_name, owner_cls)

    def _ann_expr_to_kinds(self, node: ast.expr, mod_name: str, owner_cls: ClsKey | None) -> set[Kind]:
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
            left = self._ann_expr_to_kinds(node.left, mod_name, owner_cls)
            right = self._ann_expr_to_kinds(node.right, mod_name, owner_cls)
            # Treat `X | Any` as `X` for propagation (same as gen_stubs.py's optional-None return convention)
            if isinstance(node.right, ast.Name) and node.right.id in ('Any', 'Incomplete'):
                return left
            if isinstance(node.left, ast.Name) and node.left.id in ('Any', 'Incomplete'):
                return right
            return left | right
        if isinstance(node, ast.Constant) and node.value is None:
            return {'None'}
        if isinstance(node, ast.Name):
            n = node.id
            if n in ('Any', 'Incomplete'):
                return set()
            if n == '_Array':
                return {'Array'}
            if n in ('bool', 'int', 'float', 'complex', 'str', 'bytes'):
                return {n}
            if n == 'Self' and owner_cls is not None:
                return {Obj(owner_cls, owner=owner_cls, same=True)}
            mod = self.modules.get(mod_name)
            if mod and n in mod.classes:
                return {Obj((mod_name, n))}
            return set()
        if isinstance(node, ast.Subscript):
            base = ast.unparse(node.value)
            if base == 'NDArray':
                return {'Array'}
            if base == 'list':
                return {'list'}
            if base == 'dict':
                return {'dict'}
            if base == 'set':
                return {'set'}
            if base == 'tuple':
                elts = node.slice.elts if isinstance(node.slice, ast.Tuple) else [node.slice]
                if len(elts) > 6 or any(isinstance(e, ast.Constant) and e.value is Ellipsis for e in elts):
                    return set()
                items: list[Kind] = []
                for e in elts:
                    ek = self._ann_expr_to_kinds(e, mod_name, owner_cls) - {UNKNOWN}
                    if len(ek) == 1:
                        items.append(next(iter(ek)))
                    else:
                        items.append(UNKNOWN)
                return {Tup(tuple(items))}
            return set()
        parts = dotted_name(node)
        if parts and len(parts) >= 2 and parts[0] == 'pyscf':
            t_mod = '.'.join(parts[:-1])
            t_name = parts[-1]
            m = self.modules.get(t_mod)
            if m and t_name in m.classes:
                return {Obj((t_mod, t_name))}
        return set()

    def infer_all(self, overrides: dict[str, Any] | None = None) -> None:
        if overrides:
            self.seed_from_overrides(overrides)
        # Round 0: seed obvious class/self attribute types & trivial function returns
        self._infer_attributes()
        # Fixed-point iteration over all functions and methods
        for _ in range(5):
            changed = self._infer_returns_pass()
            self._infer_attributes()
            if not changed:
                break
        # Clear method_kinds cache after inference completes
        self._method_kinds_cache.clear()
        self._attr_kinds_cache.clear()

    def _infer_attributes(self) -> None:
        for mod in self.modules.values():
            for cls in mod.classes.values():
                cls.attr_kinds.clear()
                cls_key = (mod.name, cls.name)
                # Build parameter doc/default map from __init__ if present
                init_env: dict[str, set[Kind]] = {}
                init_fn = cls.methods.get('__init__')
                if init_fn is not None:
                    init_env = self._initial_param_env(init_fn, cls_key)

                for attr, expr in cls.class_attrs.items():
                    if expr is not None:
                        ks = self._eval_expr(expr, mod.name, None, None, {})
                        cls.attr_kinds[attr] |= (ks or {UNKNOWN})
                for attr, exprs in cls.self_attrs.items():
                    for expr in exprs:
                        if expr is None:
                            cls.attr_kinds[attr].add(UNKNOWN)
                        else:
                            ks = self._eval_expr(expr, mod.name, cls_key,
                                                 init_fn.local_imports if init_fn else None, init_env)
                            cls.attr_kinds[attr] |= (ks or {UNKNOWN})

    def _initial_param_env(self, fn: FuncInfo, owner_cls: ClsKey | None) -> dict[str, set[Kind]]:
        env: dict[str, set[Kind]] = {}
        args = fn.node.args
        all_pos = args.posonlyargs + args.args
        defaults = [None] * (len(all_pos) - len(args.defaults)) + list(args.defaults)
        docs = doc_types(fn.docstring)

        for idx, (arg, default) in enumerate(zip(all_pos, defaults)):
            if idx == 0 and owner_cls is not None and not fn.is_static:
                env[arg.arg] = {Obj(owner_cls, owner=owner_cls, same=True)}
                continue
            ks: set[Kind] = set()
            dt = docs.get(arg.arg)
            if dt == 'Mole':
                ks.add(Obj(('pyscf.gto.mole', 'MoleBase')))
            elif dt == 'Cell':
                ks.add(Obj(('pyscf.pbc.gto.cell', 'Cell')))
            elif dt == 'SCF':
                ks.add(Obj(('pyscf.scf.hf', 'SCF')))
            elif dt is not None:
                ks.add(dt)
            elif arg.arg == 'mol':
                ks.add(Obj(('pyscf.gto.mole', 'MoleBase')))
            elif arg.arg == 'cell':
                ks.add(Obj(('pyscf.pbc.gto.cell', 'Cell')))
            elif arg.arg in ('mf', '_scf'):
                ks.add(Obj(('pyscf.scf.hf', 'SCF')))
            if default is not None:
                lk = literal_kind(default)
                if lk in ('bool', 'str'):
                    ks.add(lk)
            if ks:
                env[arg.arg] = ks
        return env

    def _infer_returns_pass(self) -> bool:
        changed = False
        for mod in self.modules.values():
            for fn in mod.functions.values():
                if self._infer_func_returns(fn):
                    changed = True
            for cls in mod.classes.values():
                for fn in cls.methods.values():
                    if self._infer_func_returns(fn):
                        changed = True
        return changed

    def _infer_func_returns(self, fn: FuncInfo) -> bool:
        if fn.override_seeded:
            return False
        new_kinds: set[Kind]
        if fn.name == '__init__' and fn.owner_cls is not None:
            new_kinds = {'None'}
        elif fn.is_generator or fn.raise_only:
            new_kinds = set()
        elif fn.returns_none_only:
            new_kinds = {'None'}
        else:
            env = self._initial_param_env(fn, fn.owner_cls)
            self._populate_local_env(fn, env)
            rets = collect_returns(fn.node.body)
            new_kinds = set()
            if not body_always_terminates(fn.node.body):
                new_kinds.add('None')
            for r in rets:
                if r.value is None:
                    new_kinds.add('None')
                else:
                    ks = self._eval_expr(r.value, fn.module, fn.owner_cls, fn.local_imports, env)
                    if not ks:
                        new_kinds.add(UNKNOWN)
                    else:
                        new_kinds |= ks
        if new_kinds != fn.return_kinds:
            fn.return_kinds = new_kinds
            return True
        return False

    def _populate_local_env(self, fn: FuncInfo, env: dict[str, set[Kind]]) -> None:
        '''Lightweight single-pass local variable type tracking inside a function body.'''
        def walk(stmts: list[ast.stmt]) -> None:
            for stmt in stmts:
                if isinstance(stmt, ast.Assign):
                    ks = self._eval_expr(stmt.value, fn.module, fn.owner_cls, fn.local_imports, env)
                    eff = ks if ks else {UNKNOWN}
                    for target in stmt.targets:
                        if isinstance(target, ast.Name):
                            env[target.id] = env.get(target.id, set()) | eff
                        elif isinstance(target, (ast.Tuple, ast.List)):
                            tups = [k for k in ks if isinstance(k, Tup) and len(k.items) == len(target.elts)]
                            if tups and len(tups) == len(ks):
                                for idx, elt in enumerate(target.elts):
                                    if isinstance(elt, ast.Name):
                                        col = {t.items[idx] for t in tups}
                                        env[elt.id] = env.get(elt.id, set()) | (col or {UNKNOWN})
                            else:
                                for elt in target.elts:
                                    if isinstance(elt, ast.Name):
                                        env[elt.id] = env.get(elt.id, set()) | {UNKNOWN}
                elif isinstance(stmt, ast.AugAssign) and isinstance(stmt.target, ast.Name):
                    if env.get(stmt.target.id) == {'Array'}:
                        continue  # vmat *= fac works in place, so vmat is still an array
                    rhs = self._eval_expr(stmt.value, fn.module, fn.owner_cls, fn.local_imports, env)
                    if rhs:
                        env[stmt.target.id] = env.get(stmt.target.id, set()) | rhs
                    else:
                        env[stmt.target.id] = env.get(stmt.target.id, set()) | {UNKNOWN}
                elif isinstance(stmt, ast.If):
                    walk(stmt.body)
                    walk(stmt.orelse)
                elif isinstance(stmt, (ast.For, ast.While, ast.With)):
                    walk(stmt.body)
                elif isinstance(stmt, ast.Try):
                    walk(stmt.body)
                    for h in stmt.handlers:
                        walk(h.body)
                    walk(stmt.orelse)
        walk(fn.node.body)

    def _eval_expr(
        self,
        expr: ast.expr,
        mod_name: str,
        owner_cls: ClsKey | None,
        local_imports: dict[str, ImportRef] | None,
        env: dict[str, set[Kind]],
        depth: int = 0,
    ) -> set[Kind]:
        if depth > 6:
            return set()

        # Literals
        lk = literal_kind(expr)
        if lk is not None:
            return {lk}

        if isinstance(expr, ast.JoinedStr):
            return {'str'}
        if isinstance(expr, (ast.List, ast.ListComp)):
            return {'list'}
        if isinstance(expr, (ast.Dict, ast.DictComp)):
            return {'dict'}
        if isinstance(expr, (ast.Set, ast.SetComp)):
            return {'set'}
        if isinstance(expr, ast.Compare):
            return {'bool'}
        if isinstance(expr, ast.UnaryOp):
            if isinstance(expr.op, ast.Not):
                return {'bool'}
            inner = self._eval_expr(expr.operand, mod_name, owner_cls, local_imports, env, depth + 1)
            return {k for k in inner if k in ('int', 'float', 'complex', 'Array')}
        if isinstance(expr, ast.BoolOp):
            out: set[Kind] = set()
            for v in expr.values:
                out |= self._eval_expr(v, mod_name, owner_cls, local_imports, env, depth + 1)
            return out
        if isinstance(expr, ast.IfExp):
            return (self._eval_expr(expr.body, mod_name, owner_cls, local_imports, env, depth + 1)
                    | self._eval_expr(expr.orelse, mod_name, owner_cls, local_imports, env, depth + 1))
        if isinstance(expr, ast.Tuple):
            if len(expr.elts) > 6:
                return {UNKNOWN}
            cols = [self._eval_expr(e, mod_name, owner_cls, local_imports, env, depth + 1) for e in expr.elts]
            # Collapse each element to a single representative Kind if unambiguous, else UNKNOWN
            items: list[Kind] = []
            for col in cols:
                if UNKNOWN in col or not col:
                    items.append(UNKNOWN)
                    continue
                if len(col) == 1:
                    items.append(next(iter(col)))
                elif col <= set(NUMBERS):
                    items.append(widest_number(col))
                elif all(isinstance(k, Obj) for k in col):
                    cc = self.common_class([k.cls for k in col if isinstance(k, Obj)])
                    items.append(Obj(cc) if cc else UNKNOWN)
                else:
                    items.append(UNKNOWN)
            return {Tup(tuple(items))}
        if isinstance(expr, ast.BinOp):
            left = self._eval_expr(expr.left, mod_name, owner_cls, local_imports, env, depth + 1)
            right = self._eval_expr(expr.right, mod_name, owner_cls, local_imports, env, depth + 1)
            if isinstance(expr.op, ast.Mod) and 'str' in left:
                return {'str'}
            if 'Array' in left or 'Array' in right:
                return {'Array'}
            if not left or not right or UNKNOWN in left or UNKNOWN in right:
                return set()
            if 'str' in left and 'str' in right and isinstance(expr.op, ast.Add):
                return {'str'}
            if 'list' in left and 'list' in right and isinstance(expr.op, ast.Add):
                return {'list'}
            nums = (left | right) & set(NUMBERS)
            if nums and (left <= set(NUMBERS) | {'bool'}) and (right <= set(NUMBERS) | {'bool'}):
                if isinstance(expr.op, ast.Div) and nums == {'int'}:
                    return {'float'}
                return {widest_number(nums)}
            return set()
        if isinstance(expr, ast.Name):
            if expr.id in env:
                return set(env[expr.id])
            # Check module constant
            mod = self.modules.get(mod_name)
            if mod and expr.id in mod.assignments and mod.assignments[expr.id] is not None:
                lk2 = literal_kind(mod.assignments[expr.id])
                if lk2 is not None:
                    return {lk2}
            return set()
        if isinstance(expr, ast.Attribute):
            # self.attr or arr.T / arr.real / obj.attr
            recv = self._eval_expr(expr.value, mod_name, owner_cls, local_imports, env, depth + 1)
            if 'Array' in recv and expr.attr in ARRAY_ATTRS:
                return {'Array'}
            if 'Array' in recv and expr.attr in ('size', 'ndim'):
                return {'int'}
            if 'Array' in recv and expr.attr == 'shape':
                return set()
            objs = [k for k in recv if isinstance(k, Obj)]
            if objs:
                out: set[Kind] = set()
                for o in objs:
                    ak = self._raw_attribute_kinds(o.cls, expr.attr)
                    out |= ak
                return out
            return set()
        if isinstance(expr, ast.Subscript):
            # Slice of array -> Array; indexing into list/dict/tuple -> unknown
            recv = self._eval_expr(expr.value, mod_name, owner_cls, local_imports, env, depth + 1)
            if 'Array' in recv and isinstance(expr.slice, (ast.Slice, ast.Tuple)):
                if isinstance(expr.slice, ast.Slice) or any(
                    isinstance(e, ast.Slice) or (isinstance(e, ast.Constant) and e.value is Ellipsis)
                    for e in expr.slice.elts
                ):
                    return {'Array'}
            return set()
        if isinstance(expr, ast.Call):
            return self._eval_call(expr, mod_name, owner_cls, local_imports, env, depth + 1)
        return set()

    def _eval_einsum(self, call: ast.Call) -> set[Kind]:
        '''Return {'Array'} if an einsum/contract call produces an array, or empty set
        if it contracts to a scalar or has dynamic subscripts.'''
        if call.args:
            sub = extract_str_literal(call.args[0])
            if sub is not None:
                s = sub.replace(' ', '')
                if '->' in s:
                    return {'Array'} if s.split('->', 1)[1] else set()
                # Implicit mode: scalar if every index letter appears >= 2 times
                letters = [ch for ch in s if ch.isalpha()]
                if letters and all(letters.count(ch) >= 2 for ch in set(letters)):
                    return set()
                return {'Array'}
        return set()

    def _eval_call(
        self,
        call: ast.Call,
        mod_name: str,
        owner_cls: ClsKey | None,
        local_imports: dict[str, ImportRef] | None,
        env: dict[str, set[Kind]],
        depth: int,
    ) -> set[Kind]:
        func = call.func

        # Builtin constructors & helpers
        if isinstance(func, ast.Name):
            bname = func.id
            if bname in ('einsum', 'contract', '_contract', '_numpy_einsum'):
                return self._eval_einsum(call)
            if bname in ('bool', 'isinstance', 'issubclass', 'hasattr', 'callable', 'all', 'any'):
                return {'bool'}
            if bname in ('int', 'len', 'hash', 'ord', 'id'):
                return {'int'}
            if bname == 'float':
                return {'float'}
            if bname == 'complex':
                return {'complex'}
            if bname in ('str', 'repr', 'chr', 'format'):
                return {'str'}
            if bname == 'bytes':
                return {'bytes'}
            if bname in ('list', 'sorted'):
                return {'list'}
            if bname == 'dict':
                return {'dict'}
            if bname in ('set', 'frozenset'):
                return {'set'}
            if bname == 'getattr' and len(call.args) >= 3:
                return self._eval_expr(call.args[2], mod_name, owner_cls, local_imports, env, depth + 1)
            if bname == 'cls' and owner_cls is not None:
                return {Obj(owner_cls, owner=owner_cls, same=False)}

        # Method call: receiver.method(...)
        if isinstance(func, ast.Attribute):
            mname = func.attr

            # super().method(...)
            if isinstance(func.value, ast.Call) and isinstance(func.value.func, ast.Name) and func.value.func.id == 'super':
                if owner_cls is not None:
                    for base in self.get_mro(owner_cls)[1:]:
                        bcls = self.get_class(base)
                        if bcls and mname in bcls.methods:
                            return set(bcls.methods[mname].return_kinds)
                return set()

            # Check numpy / scipy / lib.* calls by module/name
            parts = dotted_name(func)
            if parts:
                # Special PySCF helpers: lib.set_class, lib.view
                if parts[-1] == 'set_class' and len(call.args) >= 2:
                    return self._eval_set_class(call, mod_name, owner_cls, local_imports, env)
                if parts[-1] == 'view' and len(call.args) >= 2:
                    ck = self.resolve_class(mod_name, call.args[1], local_imports)
                    if ck is not None:
                        pub = self.nearest_public(ck)
                        return {Obj(pub)} if pub else set()
                if parts[0] in ('numpy', 'np', 'scipy', 'sp', 'lib', 'numpy_helper', 'linalg_helper', 'scipy_helper'):
                    if mname in ('einsum', 'contract'):
                        return self._eval_einsum(call)
                    if mname == 'norm':
                        # numpy.linalg.norm returns float only when axis is not given
                        has_axis = len(call.args) >= 3 or any(kw.arg == 'axis' for kw in call.keywords)
                        return {'Array'} if has_axis else {'float'}
                    if mname in ELEMENTWISE_FUNCS:
                        if call.args:
                            ak = self._eval_expr(call.args[0], mod_name, owner_cls, local_imports, env, depth + 1)
                            if 'Array' in ak:
                                return {'Array'}
                            if ak and ak <= set(NUMBERS) | {'bool'}:
                                if mname in ('real', 'imag', 'abs', 'fabs', 'absolute', 'angle'):
                                    return {'float'}
                                return {'float'} if 'complex' not in ak else {'complex'}
                        return set()
                    if mname in ARRAY_FUNCS:
                        return {'Array'}
                    if mname in ARRAY_TUPLE2_FUNCS:
                        return {Tup(('Array', 'Array'))}
                    if mname in ARRAY_TUPLE3_FUNCS:
                        return {Tup(('Array', 'Array', 'Array'))}
                    if mname in FLOAT_FUNCS:
                        return {'float'}
                    if mname in INT_FUNCS:
                        return {'int'}
                    if mname in BOOL_FUNCS:
                        return {'bool'}

            # Evaluate receiver expression
            recv = self._eval_expr(func.value, mod_name, owner_cls, local_imports, env, depth + 1)
            if 'Array' in recv:
                if mname in ARRAY_METHODS:
                    return {'Array'}
                if mname == 'tolist':
                    return {'list'}
                if mname in ('all', 'any'):
                    return {'bool'}
            if 'str' in recv:
                if mname in ('join', 'strip', 'lstrip', 'rstrip', 'lower', 'upper', 'replace', 'format'):
                    return {'str'}
                if mname in ('split', 'splitlines', 'rsplit'):
                    return {'list'}
                if mname in ('startswith', 'endswith', 'isdigit', 'isalpha', 'isalnum'):
                    return {'bool'}
                if mname in ('find', 'rfind', 'index', 'count'):
                    return {'int'}

            objs = [k for k in recv if isinstance(k, Obj)]
            if objs:
                # self.copy(), self.set(...), self.run(...), self.reset(...)
                if mname in ('copy', 'set', 'run', 'check_sanity'):
                    return set(objs)
                if mname == 'view' and call.args:
                    arg0 = call.args[0]
                    if isinstance(arg0, ast.Attribute) and arg0.attr == '__class__':
                        return set(objs)
                    ck = self.resolve_class(mod_name, arg0, local_imports)
                    if ck is not None:
                        pub = self.nearest_public(ck)
                        return {Obj(pub)} if pub else set()
                    return set()
                # Known Mole/Cell methods
                if any(self.is_subclass(o.cls, ('pyscf.gto.mole', 'MoleBase')) for o in objs):
                    if mname in MOLE_ARRAY_METHODS:
                        return {'Array'}
                    if mname in MOLE_FLOAT_METHODS:
                        return {'float'}
                    if mname in MOLE_INT_METHODS:
                        return {'int'}
                    if mname in MOLE_STR_METHODS:
                        return {'str'}
                    if mname in MOLE_BOOL_METHODS:
                        return {'bool'}
                # Look up method on receiver classes
                out: set[Kind] = set()
                for o in objs:
                    res = self._lookup_class_method_kinds(o.cls, mname, o)
                    out |= res
                if out:
                    return out

        # Direct call to a PySCF class or function
        ck = self.resolve_class(mod_name, func, local_imports)
        if ck is not None:
            pub = self.nearest_public(ck)
            if pub is not None:
                if owner_cls is not None and self.is_subclass(pub, owner_cls):
                    return {Obj(pub, owner=owner_cls, same=False)}
                return {Obj(pub)}
            return set()

        fnk = self.resolve_func(mod_name, func, local_imports)
        if fnk is not None:
            if fnk in (('pyscf.lib.numpy_helper', 'einsum'), ('pyscf.lib.numpy_helper', 'contract')):
                return self._eval_einsum(call)
            fn = self.get_func(fnk)
            if fn is not None:
                # Check if fn returns lib.set_class(..., (..., first_arg.__class__))
                if call.args and self._func_preserves_first_arg_class(fn):
                    arg0_kinds = self._eval_expr(call.args[0], mod_name, owner_cls, local_imports, env, depth + 1)
                    arg0_objs = [k for k in arg0_kinds if isinstance(k, Obj)]
                    if arg0_objs:
                        return set(arg0_objs)
                return set(fn.return_kinds)

        return set()

    def _eval_set_class(
        self,
        call: ast.Call,
        mod_name: str,
        owner_cls: ClsKey | None,
        local_imports: dict[str, ImportRef] | None,
        env: dict[str, set[Kind]],
    ) -> set[Kind]:
        '''lib.set_class(obj, (Mixin, mf.__class__)) -> returns Scanner class if Mixin is a
        public SinglePointScanner/GradScanner, otherwise preserves mf's class.'''
        bases_arg = call.args[1]
        if isinstance(bases_arg, (ast.Tuple, ast.List)):
            scanner_bases = {('pyscf.lib.misc', 'SinglePointScanner'), ('pyscf.lib.misc', 'GradScanner')}
            for elt in bases_arg.elts:
                ck = self.resolve_class(mod_name, elt, local_imports)
                if ck is not None and not ck[1].startswith('_'):
                    if any(self.is_subclass(ck, sb) for sb in scanner_bases):
                        return {Obj(ck)}
            # Check for X.__class__ in bases (e.g. density_fit, solvent, newton)
            for elt in bases_arg.elts:
                if isinstance(elt, ast.Attribute) and elt.attr == '__class__':
                    inner = self._eval_expr(elt.value, mod_name, owner_cls, local_imports, env)
                    objs = [k for k in inner if isinstance(k, Obj)]
                    if objs:
                        return set(objs)
            # Otherwise return nearest public of any base
            for elt in bases_arg.elts:
                ck = self.resolve_class(mod_name, elt, local_imports)
                if ck is not None:
                    pub = self.nearest_public(ck)
                    if pub is not None:
                        return {Obj(pub)}
        return set()

    def _func_preserves_first_arg_class(self, fn: FuncInfo) -> bool:
        '''True if fn returns lib.set_class(..., (..., first_param.__class__)) for a non-scanner mixin.'''
        if fn.name == 'as_scanner':
            return False
        args = fn.node.args.posonlyargs + fn.node.args.args
        if not args:
            return False
        first = args[0].arg
        for r in collect_returns(fn.node.body):
            if isinstance(r.value, ast.Call):
                parts = dotted_name(r.value.func)
                if parts and parts[-1] == 'set_class' and len(r.value.args) >= 2:
                    bases = r.value.args[1]
                    if isinstance(bases, (ast.Tuple, ast.List)):
                        for elt in bases.elts:
                            if (isinstance(elt, ast.Attribute) and elt.attr == '__class__'
                                    and isinstance(elt.value, ast.Name) and elt.value.id == first):
                                return True
        return False

    def _lookup_class_method_kinds(self, cls_key: ClsKey, name: str, recv_obj: Obj) -> set[Kind]:
        for base in self.get_mro(cls_key):
            bcls = self.get_class(base)
            if bcls is None:
                continue
            if name in bcls.methods:
                fn = bcls.methods[name]
                ks = set(fn.return_kinds)
                # Rebind Self if returned
                rebound: set[Kind] = set()
                for k in ks:
                    if isinstance(k, Obj) and k.same and k.owner == base:
                        rebound.add(recv_obj)
                    else:
                        rebound.add(k)
                return rebound
            if name in bcls.members:
                mem = bcls.members[name]
                if mem.kind == 'class_as_method' and mem.target_cls is not None:
                    pub = self.nearest_public(mem.target_cls)
                    return {Obj(pub)} if pub else set()
                if mem.kind == 'func_ref' and mem.target_mod and mem.target_name:
                    fn = self.get_func((mem.target_mod, mem.target_name))
                    if fn is not None:
                        if self._func_preserves_first_arg_class(fn):
                            return {recv_obj}
                        return set(fn.return_kinds)
                if mem.kind in ('alias', 'method_alias', 'module_method') and mem.target_mod and mem.target_name:
                    if '.' in mem.target_name:
                        cn, mn = mem.target_name.split('.', 1)
                        return self._lookup_class_method_kinds((mem.target_mod, cn), mn, recv_obj)
                    fn = self.get_func((mem.target_mod, mem.target_name))
                    if fn is not None:
                        return set(fn.return_kinds)
        return set()

    def _raw_attribute_kinds(self, cls_key: ClsKey, attr: str) -> set[Kind]:
        for base in self.get_mro(cls_key):
            bcls = self.get_class(base)
            if bcls is None:
                continue
            if bcls.attr_kinds.get(attr):
                return set(bcls.attr_kinds[attr])
            if attr in bcls.methods and bcls.methods[attr].is_property:
                return set(bcls.methods[attr].return_kinds)
        return set()

    # -- Query helpers (used by StaticStubWriter)

    def class_doc_types(self, cls_key: ClsKey) -> dict[str, str | None]:
        if cls_key in self._doc_types_cache:
            return self._doc_types_cache[cls_key]
        found: dict[str, str | None] = {}
        for base in self.get_mro(cls_key):
            bcls = self.get_class(base)
            if bcls is not None:
                for name, kind in doc_types(bcls.docstring).items():
                    found.setdefault(name, kind)
        self._doc_types_cache[cls_key] = found
        return found

    def data_attributes(self, cls_key: ClsKey) -> tuple[str, ...]:
        if cls_key in self._data_attrs_cache:
            return self._data_attrs_cache[cls_key]
        cls = self.get_class(cls_key)
        if cls is None:
            return ()
        method_names = set(cls.methods) | set(cls.members)
        # Also exclude names that are methods/properties on any base class
        base_method_names: set[str] = set()
        for base in cls.mro[1:]:
            bcls = self.get_class(base)
            if bcls is not None:
                base_method_names |= set(bcls.methods) | set(bcls.members)
        names: list[str] = []
        seen: set[str] = set()
        for n in cls.class_attrs:
            if not n.startswith('__') and n not in method_names and n not in base_method_names and n not in seen:
                seen.add(n)
                names.append(n)
        for n in cls.self_attrs:
            if not n.startswith('__') and n not in method_names and n not in base_method_names and n not in seen:
                seen.add(n)
                names.append(n)
        res = tuple(names)
        self._data_attrs_cache[cls_key] = res
        return res

    def attribute_kinds(self, cls_key: ClsKey, name: str) -> set[Kind]:
        key = (cls_key, name)
        if key in self._attr_kinds_cache:
            return self._attr_kinds_cache[key]
        kinds: set[Kind] = set()
        for sub in (cls_key, *self.subclasses.get(cls_key, ())):
            scls = self.get_class(sub)
            if scls is not None and name in scls.attr_kinds:
                kinds |= scls.attr_kinds[name]
        # Also include inherited class_attr if not overridden
        if not kinds:
            for base in self.get_mro(cls_key)[1:]:
                bcls = self.get_class(base)
                if bcls is not None and name in bcls.attr_kinds:
                    kinds |= bcls.attr_kinds[name]
                    break
        self._attr_kinds_cache[key] = kinds
        return kinds

    def method_kinds(self, cls_key: ClsKey, name: str) -> set[Kind]:
        '''Return kinds across cls_key, its subclasses, and multiple-inheritance siblings
        that take precedence over cls_key in a shared subclass MRO (ensures LSP soundness).'''
        key = (cls_key, name)
        if key in self._method_kinds_cache:
            return self._method_kinds_cache[key]
        kinds: set[Kind] = set()
        silent_none = False
        unobserved = False
        check_classes: list[ClsKey] = []
        seen_cls: set[ClsKey] = set()
        # First include the effective implementation of `name` on cls_key itself (via its MRO),
        # so an inherited method returning unknown is never falsely narrowed by a quirky subclass.
        for base in self.get_mro(cls_key):
            bcls = self.get_class(base)
            if bcls is not None and (name in bcls.methods or name in bcls.members):
                seen_cls.add(base)
                check_classes.append(base)
                break
        if cls_key not in seen_cls:
            seen_cls.add(cls_key)
            check_classes.append(cls_key)
        for sub in self.subclasses.get(cls_key, ()):
            if sub not in seen_cls:
                seen_cls.add(sub)
                check_classes.append(sub)
            # In multiple inheritance `class Sub(B1, B2)` where B2 == cls_key,
            # B1 precedes cls_key in Sub's MRO and effectively overrides cls_key.name.
            sub_mro = self.get_mro(sub)
            if cls_key in sub_mro:
                idx = sub_mro.index(cls_key)
                for earlier in sub_mro[:idx]:
                    if earlier not in seen_cls:
                        seen_cls.add(earlier)
                        check_classes.append(earlier)
        for sub in check_classes:
            scls = self.get_class(sub)
            if scls is None:
                continue
            if name in scls.methods:
                fn = scls.methods[name]
                if fn.raise_only:
                    continue
                if fn.returns_none_only:
                    silent_none = True
                    continue
                if not fn.return_kinds:
                    unobserved = True
                else:
                    kinds |= fn.return_kinds
            elif name in scls.members:
                mem = scls.members[name]
                mk = self.member_return_kinds(sub, mem)
                if mk is None:
                    unobserved = True
                else:
                    kinds |= mk
        if silent_none:
            kinds.add('None')
            if unobserved:
                kinds.add(UNKNOWN)
        self._method_kinds_cache[key] = kinds
        return kinds

    def member_return_kinds(self, cls_key: ClsKey, mem: MemberRef, depth: int = 0) -> set[Kind] | None:
        if depth > 6:
            return None
        if mem.kind == 'class_as_method' and mem.target_cls is not None:
            pub = self.nearest_public(mem.target_cls)
            return {Obj(pub)} if pub else None
        if mem.kind == 'invalid_method':
            return None
        if mem.kind == 'func_ref' and mem.target_mod and mem.target_name:
            fn = self.get_func((mem.target_mod, mem.target_name))
            if fn is None:
                return None
            if self._func_preserves_first_arg_class(fn):
                return {Obj(cls_key, owner=cls_key, same=True)}
            return set(fn.return_kinds) if fn.return_kinds else None
        if mem.kind in ('alias', 'method_alias', 'module_method', 'staticmethod', 'classmethod', 'property'):
            if mem.target_mod and mem.target_name:
                if '.' in mem.target_name:
                    cn, mn = mem.target_name.split('.', 1)
                    tcls = self.get_class((mem.target_mod, cn))
                    if tcls and mn in tcls.methods:
                        return set(tcls.methods[mn].return_kinds) or None
                else:
                    fn = self.get_func((mem.target_mod, mem.target_name))
                    if fn is not None:
                        return set(fn.return_kinds) or None
        if mem.kind == 'member_alias' and mem.target_mod and mem.target_name:
            tcls = self.get_class(cls_key)
            if tcls and mem.target_name in tcls.members:
                return self.member_return_kinds(cls_key, tcls.members[mem.target_name], depth + 1)
        return None


# ---------------------------------------------------------------------------------------
# Annotation formatting (mirrors tools/gen_stubs.py)
# ---------------------------------------------------------------------------------------

def annotate(
    analyzer: StaticPySCF,
    kinds: Iterable[Kind],
    ref: Callable[[ClsKey], str],
    *,
    none: str = 'Any',
    allow_self: bool = True,
) -> str | None:
    found = set(kinds)
    if not found or UNKNOWN in found:
        return None
    rest = found - {'None'}
    if not rest:
        return 'None'
    text = _annotate_values(analyzer, rest, ref, allow_self)
    if text is not None and 'None' in found:
        text = f'{text} | {none}'
    return text


def _annotate_values(
    analyzer: StaticPySCF,
    kinds: set[Kind],
    ref: Callable[[ClsKey], str],
    allow_self: bool,
) -> str | None:
    objs = [k for k in kinds if isinstance(k, Obj)]
    tups = [k for k in kinds if isinstance(k, Tup)]
    if len(objs) == len(kinds):
        owners = {k.owner for k in objs}
        if allow_self and None not in owners and (all(k.same for k in objs) or len(owners) > 1):
            return 'Self'
        base = analyzer.common_class([k.cls for k in objs])
        return ref(base) if base is not None else None
    if len(tups) == len(kinds):
        if len({len(t.items) for t in tups}) != 1:
            return None
        columns = zip(*(t.items for t in tups))
        items = [annotate(analyzer, set(col), ref, allow_self=False) or 'Incomplete' for col in columns]
        return f"tuple[{', '.join(items)}]" if items else 'tuple[()]'
    if objs or tups:
        return None
    if kinds <= set(NUMBERS):
        return widest_number(kinds)
    if len(kinds) == 1:
        k = next(iter(kinds))
        return RENDER.get(k) if isinstance(k, str) else None
    return None


# ---------------------------------------------------------------------------------------
# Stub Writer
# ---------------------------------------------------------------------------------------

class StaticStubWriter:
    '''Writes the .pyi stub for one statically analyzed module.'''

    def __init__(
        self,
        analyzer: StaticPySCF,
        mod: ModuleInfo,
        overrides: dict[str, Any],
        all_overrides: dict[str, Any] | None = None,
    ):
        self.az = analyzer
        self.mod = mod
        self.name = mod.name
        self.overrides = overrides
        self.all_overrides = all_overrides or {}
        self.modules: set[str] = set()
        self.reexports: dict[str, None] = {}
        self.shadowed: frozenset[str] = frozenset()
        self.type_aliases: set[str] = set()
        self.typed = 0
        self.functions = 0
        self._defined_local_classes = set(mod.classes)

    def ref(self, cls_key: ClsKey) -> str:
        cmod, cname = cls_key
        if cmod != self.name:
            self.modules.add(cmod)
            return f'{cmod}.{cname}'
        if cname in self.shadowed:
            self.type_aliases.add(cname)
            return f'_{cname}_t'
        return cname

    def doc_annotation(self, kind: str, *, for_param: bool = False) -> str:
        nullable = kind.endswith('?')
        if nullable:
            kind = kind[:-1]
        if kind == 'Mole':
            text = self.ref(('pyscf.gto.mole', 'MoleBase'))
        elif kind == 'Cell':
            text = self.ref(('pyscf.pbc.gto.cell', 'Cell'))
        elif kind == 'SCF':
            text = self.ref(('pyscf.scf.hf', 'SCF'))
        elif kind == 'Grids':
            if self.name.startswith('pyscf.pbc'):
                u = self.ref(('pyscf.pbc.dft.gen_grid', 'UniformGrids'))
                b = self.ref(('pyscf.pbc.dft.gen_grid', 'BeckeGrids'))
                text = f'{u} | {b}'
            else:
                text = self.ref(('pyscf.dft.gen_grid', 'Grids'))
        elif kind == 'Logger':
            text = self.ref(('pyscf.lib.logger', 'Logger'))
        elif kind == 'Array' and for_param:
            text = '_ArrayLike'
        elif kind in RENDER:
            text = RENDER[kind]
        else:
            return 'Incomplete'
        return f'{text} | None' if nullable else text

    def _param_type_by_convention(self, pname: str, dflt_lk: Kind | None, func_name: str = '') -> str | None:
        '''Safe PySCF-wide parameter type conventions when docstring does not specify a type.'''
        if pname in LOOSE_PARAMS:
            return None
        # Object conventions
        if pname == 'mol' and dflt_lk in (None, 'None'):
            return self.ref(('pyscf.gto.mole', 'MoleBase'))
        if pname == 'cell' and dflt_lk in (None, 'None') and (
            self.name.startswith('pyscf.pbc') or self.name.startswith('pyscf.qmmm.pbc')
        ):
            return self.ref(('pyscf.pbc.gto.cell', 'Cell'))
        if pname == 'mf' and dflt_lk in (None, 'None'):
            return self.ref(('pyscf.scf.hf', 'SCF'))
        if pname == 'verbose' and dflt_lk in (None, 'None', 'int'):
            return f"int | {self.ref(('pyscf.lib.logger', 'Logger'))}"
        if pname == 'log' and dflt_lk in (None, 'None'):
            return self.ref(('pyscf.lib.logger', 'Logger'))
        if pname == 'mycc' and dflt_lk in (None, 'None'):
            return self.ref(('pyscf.cc.ccsd', 'CCSDBase'))
        if pname == 'cc' and dflt_lk in (None, 'None') and (
            self.name.startswith('pyscf.cc') or self.name.startswith('pyscf.pbc.cc')
        ):
            return self.ref(('pyscf.cc.ccsd', 'CCSDBase'))
        if pname == 'mp' and dflt_lk in (None, 'None') and (
            self.name.startswith('pyscf.mp') or self.name.startswith('pyscf.pbc.mp')
        ):
            return self.ref(('pyscf.mp.mp2', 'MP2Base'))
        if pname == 'myci' and dflt_lk in (None, 'None'):
            return self.ref(('pyscf.ci.cisd', 'CISD'))
        if pname == 'mc' and dflt_lk in (None, 'None') and self.name.startswith(('pyscf.mcscf', 'pyscf.grad', 'pyscf.solvent')):
            return self.ref(('pyscf.mcscf.casci', 'CASBase'))
        if pname in ('tdobj', 'td') and dflt_lk in (None, 'None') and self.name.startswith(('pyscf.tdscf', 'pyscf.pbc.tdscf', 'pyscf.grad', 'pyscf.solvent')):
            return self.ref(('pyscf.tdscf.rhf', 'TDBase'))
        if pname == 'mf_grad' and dflt_lk in (None, 'None'):
            return self.ref(('pyscf.grad.rhf', 'GradientsBase'))
        if pname == 'hessobj' and dflt_lk in (None, 'None'):
            return self.ref(('pyscf.hessian.rhf', 'HessianBase'))
        if pname == 'grids' and dflt_lk in (None, 'None'):
            if self.name.startswith('pyscf.pbc'):
                return f"{self.ref(('pyscf.pbc.dft.gen_grid', 'UniformGrids'))} | {self.ref(('pyscf.pbc.dft.gen_grid', 'BeckeGrids'))}"
            return self.ref(('pyscf.dft.gen_grid', 'Grids'))
        if pname == 'callback' and dflt_lk in (None, 'None'):
            return 'Callable[..., Any]'
        # Numeric / domain scalar conventions
        if pname in PARAM_INT_NAMES and dflt_lk in (None, 'None', 'int', 'bool'):
            return 'int'
        if pname == 'relativity' and dflt_lk in (None, 'None', 'int', 'bool'):
            return 'int | bool'
        if pname in PARAM_FLOAT_NAMES and dflt_lk in (None, 'None', 'int', 'float'):
            return 'float'
        if pname in ('nelec', 'nelecas', 'nocc', 'nmo', 'ncore') and dflt_lk in (None, 'None', 'int'):
            return 'int | Sequence[int]'
        if pname == 'frozen' and dflt_lk in (None, 'None', 'int'):
            return 'int | Sequence[Any] | _Array'
        if pname == 'atmlst' and dflt_lk in (None, 'None'):
            return 'Sequence[int] | _Array'
        if pname == 'shls_slice' and dflt_lk in (None, 'None'):
            return 'Sequence[int]'
        if pname == 'chkfile' and dflt_lk in (None, 'None', 'str', 'bool'):
            return 'str | bool'
        if pname == 'chkfile_name' and dflt_lk in (None, 'None', 'str'):
            return 'str'
        if pname == 'xc' and dflt_lk in (None, 'None', 'str'):
            return 'str'
        if pname == 'xc_code' and dflt_lk in (None, 'None', 'str', 'int'):
            return 'str | int | np.integer[Any]'
        if pname in ('kpts', 'kpts_band') and dflt_lk in (None, 'None'):
            if self.name.startswith('pyscf.pbc'):
                return f"_ArrayLike | {self.ref(('pyscf.pbc.lib.kpts', 'KPoints'))}"
            return '_ArrayLike'
        if pname == 'out' and func_name != 'to_gpu' and dflt_lk in (None, 'None'):
            return '_Array'
        if pname in PARAM_ARRAYLIKE_NAMES and dflt_lk in (None, 'None', 'int', 'float'):
            return '_ArrayLike'
        return None

    def method_returns(self, cls_key: ClsKey, name: str, allow_self: bool = True) -> str | None:
        return annotate(self.az, self.az.method_kinds(cls_key, name), self.ref, allow_self=allow_self)

    def attribute_type(self, cls_key: ClsKey, name: str) -> str | None:
        cls = self.az.get_class(cls_key)
        kinds = self.az.attribute_kinds(cls_key, name)
        default_expr = cls.class_attrs.get(name) if cls is not None else None
        has_default = cls is not None and name in cls.class_attrs
        default_lk = literal_kind(default_expr)
        docs = self.az.class_doc_types(cls_key)
        if name in docs:
            doc_kind = docs[name]
            if doc_kind is None:
                return None
            text = self.doc_annotation(doc_kind, for_param=False)
            if name == 'chkfile' and text in ('str', 'str | None'):
                text = 'str | bool | None'
            if (default_lk == 'None' or 'None' in kinds) and not text.endswith('| None'):
                text += ' | None'
            return self._unshadow_builtins(text)
        # Same safety rule as gen_stubs.py: an option defaulted to 0 or True/False often
        # accepts more than int/bool, and e_tot = 0 is really float.
        if name != 'converged':
            if (has_default and default_lk in ('int', 'bool')) or (kinds and kinds <= {'int', 'bool', 'None'}):
                return None
        text = annotate(self.az, kinds, self.ref, none='None', allow_self=False)
        if text is None or text == 'None':
            return None
        return self._unshadow_builtins(text)

    def _unshadow_builtins(self, text: str) -> str:
        builtins_check = ('set', 'list', 'dict', 'tuple', 'int', 'float', 'bool', 'str', 'bytes', 'object')
        for b in builtins_check:
            if b in self.shadowed and re.search(rf'(?<![.\w]){b}\b', text):
                text = re.sub(rf'(?<![.\w]){b}\b', f'builtins.{b}', text)
                self.modules.add('builtins')
        return text

    def parameters_from_ast(
        self,
        args: ast.arguments,
        doc: str | None,
        implicit: str | None = None,
        extra_default_names: set[str] | None = None,
        all_pos_default_none: bool = False,
        func_name: str = '',
    ) -> str:
        parts: list[str] = [implicit] if implicit else []
        docs = doc_types(doc)

        posonly = list(args.posonlyargs)
        normal = list(args.args)
        all_pos = posonly + normal
        pos_defaults: list[ast.expr | None] = [None] * (len(all_pos) - len(args.defaults)) + list(args.defaults)

        # Drop receiver parameter when implicit is set (self/cls)
        if implicit and all_pos:
            if posonly:
                posonly = posonly[1:]
            else:
                normal = normal[1:]
            all_pos = all_pos[1:]
            pos_defaults = pos_defaults[1:]

        def _infer_one_param(raw_name: str, dflt_lk: Kind | None) -> str:
            text = 'Incomplete'
            dt = docs.get(raw_name)
            if dt:
                base_dt = dt[:-1] if dt.endswith('?') else dt
                nullable_dt = dt.endswith('?')
                if dflt_lk == 'bool' and base_dt == 'str':
                    text = 'bool'
                elif raw_name == 'verbose' and base_dt == 'int':
                    text = f"int | {self.ref(('pyscf.lib.logger', 'Logger'))}"
                    if nullable_dt:
                        text += ' | None'
                elif raw_name == 'chkfile' and base_dt == 'str':
                    text = 'str | bool | None' if nullable_dt else 'str | bool'
                elif raw_name in ('kpts', 'kpts_band') and base_dt in ('Array', 'ArrayLike') and self.name.startswith('pyscf.pbc'):
                    text = f"_ArrayLike | {self.ref(('pyscf.pbc.lib.kpts', 'KPoints'))}"
                    if nullable_dt:
                        text += ' | None'
                else:
                    text = self.doc_annotation(dt, for_param=(raw_name != 'out'))
            else:
                conv = self._param_type_by_convention(raw_name, dflt_lk, func_name=func_name)
                if conv is not None:
                    text = conv
                elif raw_name not in docs and raw_name not in LOOSE_PARAMS and dflt_lk in ('bool', 'str'):
                    text = str(dflt_lk)
            if dflt_lk == 'None' and text != 'Incomplete' and not text.endswith('| None'):
                text += ' | None'
            return text

        # Track whether any preceding positional arg got a default (valid Python syntax)
        seen_default = False
        for idx, (arg, default) in enumerate(zip(all_pos, pos_defaults)):
            pname = safe_param_name(arg.arg)
            dflt_lk = literal_kind(default)
            is_default = default is not None
            if all_pos_default_none or (extra_default_names and arg.arg in extra_default_names):
                is_default = True
                if default is None:
                    dflt_lk = 'None'
            if seen_default:
                is_default = True
            if is_default:
                seen_default = True

            text = _infer_one_param(arg.arg, dflt_lk)
            parts.append(f'{pname}: {text}' + (' = ...' if is_default else ''))
            if posonly and idx == len(posonly) - 1:
                parts.append('/')

        if args.vararg is not None:
            parts.append(f'*{safe_param_name(args.vararg.arg)}: Any')
        elif args.kwonlyargs:
            parts.append('*')

        for kwarg, kwdefault in zip(args.kwonlyargs, args.kw_defaults):
            pname = safe_param_name(kwarg.arg)
            dflt_lk = literal_kind(kwdefault)
            text = _infer_one_param(kwarg.arg, dflt_lk)
            parts.append(f'{pname}: {text}' + ('' if kwdefault is None else ' = ...'))

        if args.kwarg is not None:
            parts.append(f'**{safe_param_name(args.kwarg.arg)}: Any')

        return ', '.join(parts)

    def count(self, returns: str | None) -> str:
        self.functions += 1
        if returns is not None:
            self.typed += 1
        return returns or 'Incomplete'

    def base_name(self, base: ClsKey | str) -> str:
        if isinstance(base, str):
            if base == 'np.ndarray':
                return '_Array'
            return base
        cmod, cname = base
        if cmod == self.name:
            return cname
        self.modules.add(cmod)
        return f'{cmod}.{cname}'

    def render_func_method(self, cls_key: ClsKey, name: str, fn: FuncInfo) -> list[str]:
        returns = 'None' if name == '__init__' else self.method_returns(cls_key, name, not fn.is_static)
        if returns is not None:
            returns = self._unshadow_builtins(returns)
        text = self.count(returns)
        if name == '__exit__' and not fn.is_static and not fn.is_classmethod:
            args = fn.node.args
            all_pos = args.posonlyargs + args.args
            if len(all_pos) >= 4:
                p1, p2, p3 = (safe_param_name(a.arg) for a in all_pos[1:4])
                return [f'def __exit__(self, {p1}: object, {p2}: object, {p3}: object) -> {text}: ...']
            if args.vararg is not None:
                return [f'def __exit__(self, *{safe_param_name(args.vararg.arg)}: object) -> {text}: ...']
            return [f'def __exit__(self, exc_type: object, exc_val: object, exc_tb: object) -> {text}: ...']
        if fn.is_property:
            # Ensure setter exists if any base class defines this name as writable
            needs_setter = fn.has_setter or self._base_has_writable_attr(cls_key, name)
            lines = ['@property', f'def {name}(self) -> {text}: ...']
            if needs_setter:
                lines += [f'@{name}.setter', f'def {name}(self, value: Incomplete) -> None: ...']
            return lines
        if fn.is_static:
            return ['@staticmethod', f'def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, func_name=name))}) -> {text}: ...']
        if fn.is_classmethod:
            return ['@classmethod', f"def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, 'cls', func_name=name))}) -> {text}: ..."]
        return [f"def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, 'self', func_name=name))}) -> {text}: ..."]

    def _base_has_writable_attr(self, cls_key: ClsKey, name: str) -> bool:
        for base in self.az.get_mro(cls_key)[1:]:
            bcls = self.az.get_class(base)
            if bcls is None:
                continue
            if name in bcls.methods:
                bfn = bcls.methods[name]
                if bfn.is_property and bfn.has_setter:
                    return True
                if not bfn.is_property:
                    return False
            if name in bcls.class_attrs or name in bcls.self_attrs:
                return True
        return False

    def render_member_method(self, cls_key: ClsKey, name: str, mem: MemberRef, depth: int = 0) -> list[str] | None:
        if depth > 6:
            return None
        if mem.kind == 'class_as_method':
            ret = self.method_returns(cls_key, name, allow_self=False)
            if ret is None and mem.target_cls is not None:
                # Only use concrete target_cls if no subclass overrides this method incompatibly
                has_sub_override = any(
                    (sc := self.az.get_class(sub)) is not None and (name in sc.methods or name in sc.members)
                    for sub in self.az.subclasses.get(cls_key, ())
                )
                if not has_sub_override:
                    pub = self.az.nearest_public(mem.target_cls)
                    if pub is not None:
                        ret = self.ref(pub)
            return [f'def {name}(self, *args: Any, **kwargs: Any) -> {self.count(ret)}: ...']
        if mem.kind == 'invalid_method':
            return [f'def {name}(self, *args: Any, **kwargs: Any) -> {self.count(None)}: ...']
        if mem.kind == 'func_ref' and mem.target_mod and mem.target_name:
            fn = self.az.get_func((mem.target_mod, mem.target_name))
            if fn is None:
                return [f'def {name}(self, *args: Any, **kwargs: Any) -> {self.count(None)}: ...']
            returns = self.method_returns(cls_key, name, allow_self=True)
            return [f"def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, 'self', func_name=name))}) -> {self.count(returns)}: ..."]
        if mem.kind in ('alias', 'method_alias') and mem.target_mod and mem.target_name:
            fn = self._resolve_target_fn(mem.target_mod, mem.target_name)
            if fn is None:
                return [f'def {name}(self, *args: Any, **kwargs: Any) -> {self.count(None)}: ...']
            returns = self.method_returns(cls_key, name, allow_self=not fn.is_static)
            if fn.is_property:
                needs_setter = fn.has_setter or self._base_has_writable_attr(cls_key, name)
                lines = ['@property', f'def {name}(self) -> {self.count(returns)}: ...']
                if needs_setter:
                    lines += [f'@{name}.setter', f'def {name}(self, value: Incomplete) -> None: ...']
                return lines
            if fn.is_static:
                return ['@staticmethod', f'def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, func_name=name))}) -> {self.count(returns)}: ...']
            if fn.is_classmethod:
                return ['@classmethod', f"def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, 'cls', func_name=name))}) -> {self.count(returns)}: ..."]
            return [f"def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, 'self', func_name=name))}) -> {self.count(returns)}: ..."]
        if mem.kind == 'module_method' and mem.target_mod and mem.target_name:
            fn = self._resolve_target_fn(mem.target_mod, mem.target_name)
            if fn is None:
                return [f'def {name}(self, *args: Any, **kwargs: Any) -> {self.count(None)}: ...']
            returns = self.method_returns(cls_key, name, allow_self=False)
            extra = set(mem.absences) if mem.absences is not None else None
            all_pos = mem.absences is None
            # Note: module_method prepends `self` WITHOUT dropping the first arg of fn!
            params = self._unshadow_builtins(self.parameters_from_ast(
                fn.node.args, fn.docstring, implicit=None,
                extra_default_names=extra, all_pos_default_none=all_pos,
                func_name=name,
            ))
            full_params = f'self, {params}' if params else 'self'
            return [f'def {name}({full_params}) -> {self.count(returns)}: ...']
        if mem.kind == 'staticmethod' and mem.target_mod and mem.target_name:
            fn = self._resolve_target_fn(mem.target_mod, mem.target_name)
            returns = self.method_returns(cls_key, name, allow_self=False)
            if fn is None:
                return ['@staticmethod', f'def {name}(*args: Any, **kwargs: Any) -> {self.count(returns)}: ...']
            return ['@staticmethod', f'def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, func_name=name))}) -> {self.count(returns)}: ...']
        if mem.kind == 'classmethod' and mem.target_mod and mem.target_name:
            fn = self._resolve_target_fn(mem.target_mod, mem.target_name)
            returns = self.method_returns(cls_key, name, allow_self=True)
            if fn is None:
                return ['@classmethod', f'def {name}(cls, *args: Any, **kwargs: Any) -> {self.count(returns)}: ...']
            return ['@classmethod', f"def {name}({self._unshadow_builtins(self.parameters_from_ast(fn.node.args, fn.docstring, 'cls', func_name=name))}) -> {self.count(returns)}: ..."]
        if mem.kind == 'property' and mem.target_mod and mem.target_name:
            returns = self.method_returns(cls_key, name, allow_self=True)
            return ['@property', f'def {name}(self) -> {self.count(returns)}: ...']
        if mem.kind == 'member_alias' and mem.target_name:
            cls = self.az.get_class(cls_key)
            if cls and mem.target_name in cls.members:
                return self.render_member_method(cls_key, name, cls.members[mem.target_name], depth + 1)
        return None

    def _resolve_target_fn(self, target_mod: str, target_name: str) -> FuncInfo | None:
        if '.' in target_name:
            cn, mn = target_name.split('.', 1)
            c = self.az.get_class((target_mod, cn))
            return c.methods.get(mn) if c else None
        return self.az.get_func((target_mod, target_name))

    def class_lines(self, cls: ClassInfo) -> list[str]:
        cls_key = (self.name, cls.name)
        own_names = set(cls.methods) | set(cls.members) | set(cls.class_attrs) | set(cls.self_attrs)
        self.shadowed = frozenset(own_names)
        bases = [b for b in cls.mro[1:]]
        members: dict[str, list[str]] = {}

        # 1. Data attributes (own + inherited where this class says more).
        # Mutable attributes are invariant in Python typing: never redeclare an attribute
        # with a different concrete type than a base class already declares.
        inherited: dict[str, ClsKey] = {}
        for b in reversed(bases):
            for n in self.az.data_attributes(b):
                inherited[n] = b
        own_data = set(cls.class_attrs) | set(cls.self_attrs)
        # Skip attributes that shadow methods on builtin bases (e.g. list.index)
        builtin_methods = {'index', 'count', 'append', 'extend', 'pop', 'remove', 'clear', 'keys', 'values', 'items', 'get', 'update'}
        has_builtin_container = any(b in ('list', 'dict', 'set', 'tuple') for b in cls.resolved_bases)
        for name in dict.fromkeys([*self.az.data_attributes(cls_key), *inherited]):
            if name in cls.methods or name in cls.members:
                continue
            if has_builtin_container and name in builtin_methods:
                continue
            text = self.attribute_type(cls_key, name)
            if name in inherited:
                base_cls = inherited[name]
                base_ov = self.all_overrides.get(base_cls[0], {}).get(base_cls[1], {})
                if isinstance(base_ov, dict) and name in base_ov:
                    continue  # inherit base's explicit override cleanly
                base_text = self.attribute_type(base_cls, name)
                if base_text is not None:
                    continue  # inherit base's invariant type cleanly
                if name not in own_data and text is None:
                    continue
            members[name] = [f"{name}: {text or 'Incomplete'}"]

        # 2. Methods defined in the class body
        for name, fn in cls.methods.items():
            if name.startswith('__') and name not in KEEP_DUNDER:
                continue
            if name == '__getattr__' and f'{self.name}.{cls.name}' in CLOSED_CLASSES:
                continue
            members[name] = self.render_func_method(cls_key, name, fn)

        # 3. Class-body aliases / module_methods / monkey-patched methods
        for name, mem in cls.members.items():
            if name in members:
                continue
            if name.startswith('__') and name not in KEEP_DUNDER:
                continue
            lines = self.render_member_method(cls_key, name, mem)
            if lines:
                members[name] = lines

        # 4. Inherited methods whose subclass return type is narrower than the nearest defining base's
        seen_base_methods: set[str] = set()
        for base in bases:
            bcls = self.az.get_class(base)
            if bcls is None:
                continue
            base_ov = self.all_overrides.get(base[0], {}).get(base[1], {})
            if isinstance(base_ov, dict):
                seen_base_methods.update(base_ov)
            for name in bcls.members:
                seen_base_methods.add(name)
            for name, fn in bcls.methods.items():
                if name in members or name in seen_base_methods or name.startswith('__'):
                    continue
                seen_base_methods.add(name)
                sub_ret = self.method_returns(cls_key, name, not fn.is_static)
                if (sub_ret is not None and sub_ret != 'None'
                        and self.method_returns(base, name, not fn.is_static) is None):
                    members[name] = self.render_func_method(cls_key, name, fn)

        # 5. Apply overrides from tools/stub_overrides.toml
        cls_ov = self.overrides.get(cls.name, {})
        if isinstance(cls_ov, dict):
            for name, line in cls_ov.items():
                if name == '__delete__' and isinstance(line, list):
                    for dname in line:
                        members.pop(dname, None)
                    continue
                if isinstance(line, str):
                    members[name] = line.splitlines()

        self.shadowed = frozenset()
        base_strs = [self.base_name(b) for b in cls.resolved_bases if b != 'object']
        # Deduplicate bases preserving order
        base_strs = list(dict.fromkeys(base_strs))
        head = f"class {cls.name}({', '.join(base_strs)}):" if base_strs else f'class {cls.name}:'
        body = [f'    {line}' for lines in members.values() for line in lines]
        return ['', head, *(body or ['    ...'])]

    def reexport(self, module: str, target: str, name: str) -> list[str]:
        if target == name:
            self.reexports[f'from {module} import {name} as {name}'] = None
            return []
        hidden = f'_{target}_{name}'
        self.reexports[f'from {module} import {target} as {hidden}'] = None
        return [f'{name} = {hidden}']

    def render_module_member(self, name: str) -> list[str]:
        mod = self.mod

        # 1. Defined class
        if name in mod.classes:
            return self.class_lines(mod.classes[name])

        # 2. Defined function
        if name in mod.functions:
            fn = mod.functions[name]
            returns = annotate(self.az, fn.return_kinds, self.ref, allow_self=False)
            return [f'def {name}({self.parameters_from_ast(fn.node.args, fn.docstring, func_name=name)}) -> {self.count(returns)}: ...']

        # 3. Module-level assignment (alias, constant, value)
        if name in mod.assignments or name in mod.ann_assignments:
            rhs = mod.assignments.get(name)
            if rhs is not None:
                # Check alias to local function or class
                if isinstance(rhs, ast.Name):
                    if rhs.id in mod.functions or rhs.id in mod.classes:
                        if rhs.id not in mod.deleted:
                            return [f'{name} = {rhs.id}']
                # Check alias to another pyscf module/class/function (e.g. rhf = hf, RHF = hf.RHF)
                parts = dotted_name(rhs)
                if parts:
                    res = self.az.resolve_symbol(self.name, parts)
                    if res is not None:
                        t_mod, t_name = res
                        if t_mod == self.name and t_name is not None and '.' not in t_name:
                            if t_name in mod.functions or t_name in mod.classes:
                                return [f'{name} = {t_name}']
                        elif t_mod.startswith('pyscf.') and t_name is None:
                            parent, _, child = t_mod.rpartition('.')
                            return self.reexport(parent, child, name)
                        elif t_mod.startswith('pyscf') and t_name is not None and '.' not in t_name:
                            tm = self.az.modules.get(t_mod)
                            if tm and (t_name in tm.functions or t_name in tm.classes):
                                return self.reexport(t_mod, t_name, name)
                # Literal / simple expression type
                ks = self.az._eval_expr(rhs, self.name, None, None, {})
                ks_clean = ks - {UNKNOWN, 'None'}
                if len(ks_clean) == 1:
                    k = next(iter(ks_clean))
                    if isinstance(k, str) and k in ('bool', 'int', 'float', 'str', 'Array'):
                        return [f'{name}: {RENDER[k]}']
            return [f'{name}: Incomplete']

        # 4. Imported symbol
        if name in mod.imports:
            ref = mod.imports[name]
            if ref.name is None:
                # `import pyscf.foo` or `import pyscf.foo as bar`
                if ref.module.startswith('pyscf.') and ref.module in self.az.modules:
                    parent, _, child = ref.module.rpartition('.')
                    return self.reexport(parent, child, name)
                return []
            # `from X import Y [as Z]`
            if not ref.module.startswith('pyscf'):
                return []  # numpy, scipy, stdlib
            # Skip __config__ / __all__ / __main__
            if ref.module.split('.')[-1] in SKIP_FILES or ref.name in SKIP_FILES:
                return []
            # Submodule import: `from pyscf.scf import hf`
            sub = f'{ref.module}.{ref.name}'
            if sub in self.az.modules:
                return self.reexport(ref.module, ref.name, name)
            # Symbol imported from a pyscf module
            res = self.az.resolve_symbol(ref.module, [ref.name])
            if res is not None:
                t_mod, t_name = res
                if t_mod.startswith('pyscf.') and t_name is None and t_mod in self.az.modules:
                    parent, _, child = t_mod.rpartition('.')
                    return self.reexport(parent, child, name)
                if t_mod.startswith('pyscf') and t_name is not None and '.' not in t_name and t_mod in self.az.modules:
                    tm = self.az.modules[t_mod]
                    exists = (
                        t_name in tm.functions
                        or t_name in tm.classes
                        or t_name in tm.assignments
                        or t_name in tm.ann_assignments
                        or (t_name in tm.imports and tm.imports[t_name].module.startswith('pyscf'))
                    )
                    if exists and t_name not in tm.deleted and t_name not in SKIP_FILES:
                        return self.reexport(t_mod, t_name, name)
            return []

        return []

    def render(self) -> str:
        simple: list[str] = []
        classes: list[str] = []
        post_aliases: list[str] = []
        mod_overrides = {
            k: v for k, v in self.overrides.items()
            if isinstance(v, str) and k != '__imports__'
        }
        delete_names = set(self.overrides.get('__delete__', []))

        # Emit TypeVar / new helper definitions from overrides first so subsequent defs can reference them
        emitted_overrides: set[str] = set()
        for k, ov in mod_overrides.items():
            if 'TypeVar(' in ov:
                simple.extend(ov.splitlines())
                emitted_overrides.add(k)

        emitted: set[str] = set()
        for name in self.mod.member_order:
            if name in emitted or name in self.mod.deleted or name in delete_names:
                continue
            if name in mod_overrides:
                if name not in emitted_overrides:
                    simple.extend(mod_overrides[name].splitlines())
                    emitted_overrides.add(name)
                emitted.add(name)
                continue
            if name.startswith('__') and name not in ('__getattr__', '__version__'):
                continue
            emitted.add(name)
            lines = self.render_module_member(name)
            if not lines:
                continue
            if lines[0] == '':
                classes.extend(lines)
            elif len(lines) == 1 and ' = ' in lines[0] and not lines[0].startswith('def '):
                rhs_name = lines[0].split(' = ', 1)[1].strip()
                if rhs_name in self._defined_local_classes:
                    post_aliases.extend(lines)
                else:
                    simple.extend(lines)
            else:
                simple.extend(lines)

        for k, ov in mod_overrides.items():
            if k not in emitted_overrides:
                simple.extend(ov.splitlines())

        aliases = [f'_{name}_t: TypeAlias = {name}' for name in sorted(self.type_aliases)]
        body = '\n'.join([*simple, *classes, *post_aliases, *aliases])
        prefix_aliases: list[str] = []
        if re.search(r'\b_Array\b', body):
            prefix_aliases.append('_Array: TypeAlias = NDArray[Any]')
        if re.search(r'\b_ArrayLike\b', body):
            prefix_aliases.append('_ArrayLike: TypeAlias = ArrayLike')
        if prefix_aliases:
            body = '\n'.join(prefix_aliases) + '\n\n' + body

        def used(pattern: str) -> bool:
            return re.search(pattern, body) is not None

        typing_names = [
            n for n in ('Any', 'Callable', 'Iterator', 'Literal', 'NoReturn', 'Sequence', 'TypeVar', 'overload')
            if used(rf'\b{n}\b')
        ]
        typing_ext = [n for n in ('Self', 'TypeAlias') if used(rf'\b{n}\b')]
        np_typing = [n for n in ('ArrayLike', 'NDArray') if used(rf'\b{n}\b')]
        imports: list[str] = []
        if typing_names:
            imports.append(f"from typing import {', '.join(typing_names)}")
        if used(r'\bnp\.'):
            imports.append('import numpy as np')
        if used(r'\bIncomplete\b'):
            imports.append('from _typeshed import Incomplete')
        if np_typing:
            imports.append(f"from numpy.typing import {', '.join(np_typing)}")
        if typing_ext:
            imports.append(f"from typing_extensions import {', '.join(typing_ext)}")
        imports += [f'import {m}' for m in sorted(self.modules) if used(rf'\b{re.escape(m)}\.\w')]
        extra_imports = self.overrides.get('__imports__', [])
        for imp in extra_imports:
            if imp not in imports:
                imports.append(imp)

        header = [
            f'# Generated statically by tools/static_stubs.py from PySCF {self.az.version}. Do not edit:',
            '# put corrections in tools/stub_overrides.toml and generate again.',
            '',
        ]
        sections: list[str] = ['\n'.join(header).rstrip()]
        if imports:
            sections.append('\n'.join(imports))
        if self.reexports:
            sections.append('\n'.join(self.reexports))
        if body.strip():
            sections.append(body.lstrip('\n'))
        text = '\n\n'.join(sections) + '\n'
        # Self-validate stub syntax
        ast.parse(text)
        return text


# ---------------------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------------------

def generate_static(
    out_dir: Path = REVIEWED_PKG,
    modules: list[str] | None = None,
    package_dir: Path = PYSCF_DIR,
    overrides_path: Path = OVERRIDES,
    write_manifest: bool = False,
) -> int:
    start = time.time()
    overrides = tomllib.loads(overrides_path.read_text(encoding='utf-8')) if overrides_path.exists() else {}

    az = StaticPySCF(package_dir)
    az.discover_and_parse()
    print(f'Parsed {len(az.modules)} modules from PySCF {az.version} ({time.time() - start:.1f} s)', flush=True)

    az.resolve_all()
    az.infer_all(overrides)
    print(f'Resolved MROs, attachments, and inferred types ({time.time() - start:.1f} s)', flush=True)

    wanted_names = list(modules) if modules else sorted(az.modules)
    unknown = [m for m in wanted_names if m not in az.modules]
    if unknown:
        sys.exit(f"No such module: {', '.join(unknown)}")

    if not modules and out_dir.exists():
        # Clean previously generated .pyi files cleanly
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'py.typed').write_text('partial\n', encoding='utf-8')
    if write_manifest:
        manifest_path = out_dir.parent / 'manifest.json'
        manifest_path.write_text(
            json.dumps({'version': az.version, 'full': not modules, 'mode': 'static'}) + '\n',
            encoding='utf-8',
        )

    failed: list[str] = []
    functions = typed = 0
    for name in wanted_names:
        mod = az.modules[name]
        try:
            writer = StaticStubWriter(az, mod, overrides.get(name, {}), overrides)
            text = writer.render()
        except Exception as err:
            failed.append(f'{name}: {type(err).__name__}: {err}')
            continue
        path = out_dir / mod.rel_pyi
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        functions += writer.functions
        typed += writer.typed

    pct = (100.0 * typed / functions) if functions else 0.0
    print(f'Wrote {len(wanted_names) - len(failed)} stubs to {out_dir} ({time.time() - start:.1f} s)')
    print(f'{typed} of {functions} functions ({pct:.1f}%) have a return type; the rest are Incomplete')
    if failed:
        print(f'{len(failed)} modules failed:')
        for line in failed:
            print(f'  {line[:200]}')
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Generate PySCF type stubs statically from source.')
    parser.add_argument('--out', type=Path, default=REVIEWED_PKG,
                        help=f'output stub package directory (default: {REVIEWED_PKG})')
    parser.add_argument('--modules', nargs='+', default=[], metavar='MODULE',
                        help='only these modules, e.g. pyscf.scf.hf (default: all)')
    args = parser.parse_args()
    return generate_static(out_dir=args.out, modules=args.modules or None)


if __name__ == '__main__':
    sys.exit(main())
