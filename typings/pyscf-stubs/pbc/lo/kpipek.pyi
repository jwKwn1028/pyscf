# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.pbc.lo.base

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lo import orth as orth
from pyscf.lo import boys as boys
from pyscf.lo import iao as iao
from pyscf.pbc.lo.base import KptsOrbitalLocalizer as KptsOrbitalLocalizer
from pyscf.pbc.lo.base import KptsOrbitalLocalizerReal as KptsOrbitalLocalizerReal
from pyscf.pbc.lo.base import _pack_bz2ibz as _pack_bz2ibz
from pyscf.pbc.lo.base import _unpack_ibz2bz as _unpack_ibz2bz
from pyscf.pbc.lo.base import get_kmesh as get_kmesh
from pyscf.lo.stability import stability_newton as stability_newton
from pyscf.pbc.lo.stability import pipek_stability_jacobi as pipek_stability_jacobi
from pyscf.pbc.tools import k2gamma as k2gamma

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def gen_proj_op(cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, method: str = ..., proj_data: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def atomic_pops(cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, mode: str = ..., method: str = ..., proj_data: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
def get_proj_data(cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, method: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, minao: Incomplete = ...) -> Incomplete: ...
def gen_g_hop(mlo: Incomplete, u: Incomplete = ...) -> tuple[_Array, Incomplete, _Array]: ...
def get_grad(mlo: Incomplete, u: Incomplete = ..., projk0: Incomplete = ...) -> _Array: ...

class KptsPipekMezey(pyscf.pbc.lo.base.KptsOrbitalLocalizer):
    pop_method: str
    exponent: int
    minao: Incomplete
    _proj_data: Incomplete
    maximize: Incomplete
    conv_tol_grad: float | None
    max_iters: int
    verbose: int
    max_cycle: int
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, pop_method: Incomplete = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    def get_proj_data(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., mo_coeff: _ArrayLike | None = ..., method: Incomplete = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., minao: Incomplete = ...) -> Incomplete: ...
    def gen_g_hop(self, u: Incomplete = ...) -> tuple[_Array, Incomplete, _Array]: ...
    def get_grad(self, u: Incomplete = ..., projk0: Incomplete = ...) -> _Array: ...
    def cost_function(self, u: Incomplete = ...) -> Incomplete: ...
    def atomic_pops(self, cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., mode: str = ..., method: str | None = ..., proj_data: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def stability_jacobi(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ...) -> Incomplete: ...
    def stability(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ...) -> Incomplete: ...

class KptsPipekMezeyReal(pyscf.pbc.lo.base.KptsOrbitalLocalizerReal, KptsPipekMezey):
    _proj_data: Incomplete
    maximize: Incomplete
    conv_tol_grad: float | None
    max_iters: int
    verbose: int
    max_cycle: int
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, pop_method: Incomplete = ...) -> None: ...
    def gen_g_hop(self, u: Incomplete = ...) -> tuple[_Array, Incomplete, _Array]: ...
    def get_grad(self, u: Incomplete = ..., projk0: Incomplete = ...) -> _Array: ...
KPM = KptsPipekMezey
KPipek = KptsPipekMezey
KPipekMezey = KptsPipekMezey
KPMReal = KptsPipekMezeyReal
KPipekReal = KptsPipekMezeyReal
KPipekMezeyReal = KptsPipekMezeyReal
