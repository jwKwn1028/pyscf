# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.lib.misc

from pyscf import lib as lib
from pyscf.geomopt.addons import dump_mol_geometry as dump_mol_geometry
from pyscf.pbc.grad.krhf import GradientsBase as GradientsBase

_ArrayLike: TypeAlias = ArrayLike

def optimize(method: Incomplete, assert_convergence: Incomplete = ..., include_ghost: Incomplete = ..., constraints: Incomplete = ..., callback: Callable[..., Any] | None = ..., maxsteps: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
msg: str
def kernel(method: Incomplete, assert_convergence: Incomplete = ..., include_ghost: Incomplete = ..., constraints: Incomplete = ..., callback: Callable[..., Any] | None = ..., maxsteps: Incomplete = ..., **kwargs: Any) -> tuple[bool, Incomplete]: ...

class PySCFEngine(Incomplete):
    assert_convergence: Incomplete
    maxsteps: Incomplete
    callback: Incomplete
    e_last: Incomplete
    cycle: Incomplete
    scanner: Incomplete
    cell: Incomplete
    def __init__(self, scanner: Incomplete) -> None: ...
    def calc_new(self, coords: _ArrayLike, dirname: Incomplete) -> dict[Any, Any]: ...

class GeometryOptimizer(pyscf.lib.misc.StreamObject):
    max_cycle: Incomplete
    converged: Incomplete
    params: dict[Any, Any]
    callback: Incomplete
    method: Incomplete
    _keys: set[Any]
    def __init__(self, method: Incomplete) -> None: ...
    @property
    def cell(self) -> Incomplete: ...
    @cell.setter
    def cell(self, value: Incomplete) -> None: ...
    def kernel(self, params: Incomplete = ...) -> Incomplete: ...
    def optimize(self, params: Incomplete = ...) -> Incomplete: ...

class NotConvergedError(RuntimeError):
    ...
