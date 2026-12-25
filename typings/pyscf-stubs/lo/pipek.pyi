# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lo.boys

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lo import orth as orth
from pyscf.lo import boys as boys
from pyscf.lo import iao as iao
from pyscf.lo.stability import pipek_stability_jacobi as pipek_stability_jacobi
from pyscf.lo.stability import stability_newton as stability_newton

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def atomic_pops(mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, method: str = ..., kpt: _ArrayLike | None = ..., proj_data: Incomplete = ..., mode: str | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
def gen_proj_op(mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, method: str = ..., kpt: _ArrayLike | None = ..., proj_data: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete]: ...
def get_ovlp(mol: pyscf.gto.mole.MoleBase, kpt: _ArrayLike | None = ...) -> Incomplete: ...
def becke_charge_matrices(mol: pyscf.gto.mole.MoleBase) -> list[Any]: ...
def get_proj_data(mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, method: Incomplete, kpt: _ArrayLike, minao: Incomplete = ...) -> Incomplete: ...

class PipekMezey(pyscf.lo.boys.OrbitalLocalizer):
    pop_method: str
    exponent: int
    minao: Incomplete
    _proj_data: Incomplete
    kpt: Incomplete
    maximize: Incomplete
    conv_tol_grad: float | None
    max_iters: int
    verbose: int
    max_cycle: int
    def __init__(self, mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, pop_method: Incomplete = ..., kpt: _ArrayLike | None = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    def get_proj_data(self, mol: pyscf.gto.mole.MoleBase | None = ..., mo_coeff: _ArrayLike | None = ..., method: Incomplete = ..., kpt: _ArrayLike | None = ..., minao: Incomplete = ...) -> Incomplete: ...
    def gen_g_hop(self, u: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_grad(self, u: Incomplete = ..., proj: Incomplete = ...) -> Incomplete: ...
    def cost_function(self, u: Incomplete = ..., mode: str = ...) -> Incomplete: ...
    def atomic_pops(self, mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, method: str | None = ..., kpt: _ArrayLike | None = ..., proj_data: Incomplete = ..., mode: str | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def stability_jacobi(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ...) -> Incomplete: ...
    def stability(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ...) -> Incomplete: ...

class PipekMezeyComplex(PipekMezey, pyscf.lo.boys.OrbitalLocalizerComplex):
    _proj_data: Incomplete
    kpt: Incomplete
    maximize: Incomplete
    conv_tol_grad: float | None
    max_iters: int
    verbose: int
    max_cycle: int
    def __init__(self, mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, pop_method: Incomplete = ..., kpt: _ArrayLike | None = ...) -> None: ...
    def gen_g_hop(self, u: Incomplete = ...) -> tuple[_Array, Incomplete, _Array]: ...
    def get_grad(self, u: Incomplete = ..., proj: Incomplete = ...) -> _Array: ...
PM = PipekMezey
Pipek = PipekMezey
PMComplex = PipekMezeyComplex
PipekComplex = PipekMezeyComplex
