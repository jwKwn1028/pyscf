# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.pbc.soscf.kciah

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc.soscf import kciah as kciah
from pyscf.lo.cholesky import cholesky_mos as cholesky_mos
from pyscf.lo import boys as boys
from pyscf.lo.stability import stability_loop as stability_loop
from pyscf.pbc.tools import k2gamma as k2gamma
from pyscf.pbc.lib.kpts import KPoints as KPoints
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.tools import mo_mapping as mo_mapping

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

gamma_point = _is_zero_gamma_point
def _align_phase(mo: Incomplete, mo0: Incomplete) -> _Array: ...
def wannierization(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, mo_coeff: _ArrayLike, kmesh: Incomplete = ..., refcell_only: bool = ...) -> _Array: ...
def get_kmesh(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, tol: float = ..., nmax: Incomplete = ...) -> list[Any]: ...
def remove_trs_mo(mo_coeff_trs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> _Array: ...
def _pack_bz2ibz(g: Incomplete, kpts_symm: Incomplete, sign: Incomplete = ...) -> _Array: ...
def _unpack_ibz2bz(G: Incomplete, kpts_symm: Incomplete, sign: Incomplete = ...) -> _Array: ...

class KptsOrbitalLocalizer(pyscf.lib.misc.StreamObject, pyscf.pbc.soscf.kciah.SubspaceCIAHOptimizerMixin):
    conv_tol: float
    max_cycle: Incomplete
    max_iters: Incomplete
    ah_max_cycle: Incomplete
    init_guess: str
    algorithm: str
    maximize: Incomplete
    _keys: set[Any]
    mo_coeff: _Array
    stdout: Incomplete
    cell: pyscf.pbc.gto.cell.Cell
    kpts: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> None: ...
    def rotate_orb(self, u: Incomplete = ...) -> _Array: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    def get_init_guess(self, key: bool | str = ...) -> Incomplete: ...
    def diabatization(self, mo0: Incomplete) -> _Array: ...
    def get_wannier_function(self, u: Incomplete = ..., refcell_only: bool = ...) -> _Array: ...
    def sort_orb(self, u: Incomplete) -> _Array: ...
    def stability_loop(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ..., max_cycle: int = ..., backend: str = ...) -> Incomplete: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...

class KptsOrbitalLocalizerReal(KptsOrbitalLocalizer):
    verbose: Incomplete
    stdout: Incomplete
    kpts_symm: Incomplete
    kpts: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, mo_coeff: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> None: ...
    def rotate_orb(self, u: Incomplete = ...) -> _Array: ...
    def diabatization(self, mo0: Incomplete) -> _Array: ...
