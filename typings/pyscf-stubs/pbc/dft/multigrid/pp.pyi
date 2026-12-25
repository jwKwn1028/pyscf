# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.pbc import tools as tools
from pyscf.pbc.gto import pseudo as pseudo
from pyscf.pbc.gto.pseudo import pp_int as pp_int
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.pbc.lib.kpts import KPoints as KPoints
from pyscf.pbc.df import fft as fft
from pyscf.pbc.dft.multigrid import _backend_c as __backend_c_backend

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

gamma_point = _is_zero_gamma_point
backend = __backend_c_backend
PP_WITH_RHO_CORE: bool
def make_rho_core(cell: pyscf.pbc.gto.cell.Cell, mesh: Incomplete = ..., precision: float | None = ..., atm_id: int | None = ...) -> _Array: ...
def _get_pp_without_erf(mydf: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def get_pp_loc_part1_gs(cell: pyscf.pbc.gto.cell.Cell, Gv: Incomplete) -> _Array: ...
def _get_vpplocG_part1(mydf: Incomplete, with_rho_core: Incomplete = ...) -> _Array: ...
def get_vpploc_part1_ip1(mydf: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ...) -> Incomplete: ...
def vpploc_part1_nuc_grad(mydf: Incomplete, dm: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., atm_id: int | None = ..., precision: float | None = ...) -> Incomplete: ...
def fake_cell_vloc_part1(cell: pyscf.pbc.gto.cell.Cell, atm_id: int | None = ..., precision: float | None = ...) -> tuple[pyscf.pbc.gto.cell.Cell, Incomplete]: ...
