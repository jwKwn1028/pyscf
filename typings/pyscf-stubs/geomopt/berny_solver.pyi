# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable
from _typeshed import Incomplete
import pyscf.gto.mole
import pyscf.lib.misc

from pyscf import lib as lib
from pyscf.geomopt.addons import as_pyscf_method as as_pyscf_method
from pyscf.geomopt.addons import dump_mol_geometry as dump_mol_geometry
from pyscf.geomopt.addons import symmetrize as symmetrize
from pyscf.grad.rhf import GradientsBase as GradientsBase

def to_berny_geom(mol: pyscf.gto.mole.MoleBase, include_ghost: Incomplete = ...) -> Incomplete: ...
def _geom_to_atom(mol: pyscf.gto.mole.MoleBase, geom: Incomplete, include_ghost: Incomplete) -> Incomplete: ...
def to_berny_log(pyscf_log: Incomplete) -> Incomplete: ...
def kernel(method: Incomplete, assert_convergence: Incomplete = ..., include_ghost: Incomplete = ..., callback: Callable[..., Any] | None = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...
def optimize(method: Incomplete, assert_convergence: Incomplete = ..., include_ghost: Incomplete = ..., callback: Callable[..., Any] | None = ..., **kwargs: Any) -> Incomplete: ...

class GeometryOptimizer(pyscf.lib.misc.StreamObject):
    max_cycle: Incomplete
    converged: Incomplete
    params: dict[Any, Any]
    callback: Incomplete
    method: Incomplete
    _keys: set[Any]
    def __init__(self, method: Incomplete) -> None: ...
    @property
    def mol(self) -> Incomplete: ...
    @mol.setter
    def mol(self, value: Incomplete) -> None: ...
    def kernel(self, params: Incomplete = ...) -> Incomplete: ...
    def optimize(self, params: Incomplete = ...) -> Incomplete: ...
