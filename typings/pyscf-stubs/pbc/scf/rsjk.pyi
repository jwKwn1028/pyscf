# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import gto as gto
from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.scf import _vhf as _vhf
from pyscf.pbc import gto as _gto_pbcgto
from pyscf.pbc.tools import pbc as _pbc_pbctools
from pyscf.pbc.tools import k2gamma as k2gamma
from pyscf.pbc.scf import addons as addons
from pyscf.pbc.df import aft as aft
from pyscf.pbc.df import rsdf_builder as rsdf_builder
from pyscf.pbc.df import aft_jk as aft_jk
from pyscf.pbc.df import ft_ao as ft_ao
from pyscf.lib.numpy_helper import zdotNN as zdotNN
from pyscf.lib.numpy_helper import zdotCN as zdotCN
from pyscf.lib.numpy_helper import zdotNC as zdotNC
from pyscf.pbc.df.df_jk import _ewald_exxdiv_for_G0 as _ewald_exxdiv_for_G0
from pyscf.pbc.df.df_jk import _format_dms as _format_dms
from pyscf.pbc.df.df_jk import _format_kpts_band as _format_kpts_band
from pyscf.pbc.df.df_jk import _format_jks as _format_jks
from pyscf.pbc.df.incore import libpbc as libpbc
from pyscf.pbc.df.incore import _get_cache_size as _get_cache_size
from pyscf.pbc.df.incore import LOG_ADJUST as LOG_ADJUST
from pyscf.pbc.df.incore import verify_cint_backend as verify_cint_backend
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.lib.kpts_helper import kk_adapted_iter as kk_adapted_iter
from pyscf.pbc.lib.kpts_helper import group_by_conj_pairs as group_by_conj_pairs
from pyscf.pbc.lib.kpts_helper import intersection as intersection

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbcgto = _gto_pbcgto
pbctools = _pbc_pbctools
RCUT_THRESHOLD: float
OMEGA_MIN: Incomplete
INDEX_MIN: Incomplete
def _purify(mat_kpts: Incomplete, phase: Incomplete) -> Incomplete: ...
def estimate_rcut(rs_cell: Incomplete, omega: float, precision: float | None = ..., exclude_dd_block: bool = ...) -> Incomplete: ...
def _guess_omega(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, mesh: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def estimate_ke_cutoff_for_omega(cell: pyscf.pbc.gto.cell.Cell, omega: float, precision: float | None = ...) -> Incomplete: ...
def estimate_omega_for_ke_cutoff(cell: pyscf.pbc.gto.cell.Cell, ke_cutoff: float, precision: float | None = ...) -> Incomplete: ...
def _qcond_cell0_abstract(qcond: Incomplete, seg_loc: Incomplete, seg2sh: Incomplete, nbasp: Incomplete) -> _Array: ...

class RangeSeparatedJKBuilder(pyscf.lib.misc.StreamObject):
    _keys: set[Any]
    _qindex: Incomplete
    _last_vs: tuple[Incomplete, Incomplete]
    approx_vk_lr_missing_mo: Incomplete
    _sr_without_dddd: Incomplete
    allow_drv_nodddd: Incomplete
    exclude_dd_block: Incomplete
    time_reversal_symmetry: Incomplete
    direct_scf_tol: Incomplete
    ke_cutoff: Incomplete
    cell0_basis_mask: Incomplete
    supmol_d: Incomplete
    supmol_ft: Incomplete
    supmol_sr: Incomplete
    bvk_kmesh: _Array | None
    cell_d: Incomplete
    rs_cell: Incomplete
    omega: Incomplete
    purify: Incomplete
    kpts: _Array
    mesh: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    cell: pyscf.pbc.gto.cell.Cell
    _cintopt: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ...) -> None: ...
    def has_long_range(self) -> bool: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def reset(self, cell: pyscf.pbc.gto.cell.Cell | None = ...) -> Self: ...
    def build(self, omega: float | None = ..., intor: str = ...) -> Self: ...
    @property
    def qindex(self) -> Incomplete: ...
    @qindex.setter
    def qindex(self, value: Incomplete) -> None: ...
    def _sort_qcond_cell0(self, seg_loc: Incomplete, seg2sh: Incomplete, nbasp: Incomplete, qindex: Incomplete) -> tuple[_Array, _Array, Incomplete, Incomplete]: ...
    def _get_jk_sr(self, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., with_j: bool = ..., with_k: bool = ..., omega: float | None = ..., exxdiv: Incomplete = ...) -> _Array: ...
    def get_jk(self, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., with_j: bool = ..., with_k: bool = ..., omega: float | None = ..., exxdiv: Incomplete = ...) -> Incomplete: ...
    def weighted_coulG_LR(self, kpt: _ArrayLike = ..., exx: bool = ..., mesh: Incomplete = ...) -> _Array: ...
    def weighted_coulG_SR(self, kpt: _ArrayLike = ..., exx: bool = ..., mesh: Incomplete = ...) -> Incomplete: ...
    def _get_vj_lr(self, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
    def _get_lr_j_kpts(self, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ...) -> Incomplete: ...
    def _get_vk_lr(self, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., exxdiv: Incomplete = ...) -> _Array: ...
    def _get_lr_k_kpts(self, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., exxdiv: Incomplete = ...) -> _Array: ...
    def weighted_coulG(self, kpt: _ArrayLike = ..., exx: bool = ..., mesh: Incomplete = ..., omega: float | None = ...) -> Incomplete: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
RangeSeparationJKBuilder = RangeSeparatedJKBuilder
