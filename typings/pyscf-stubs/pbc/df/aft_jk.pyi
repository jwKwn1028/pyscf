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
from pyscf.lib.numpy_helper import zdotNN as zdotNN
from pyscf.lib.numpy_helper import zdotCN as zdotCN
from pyscf.lib.numpy_helper import zdotNC as zdotNC
from pyscf.pbc import gto as _gto_pbcgto
from pyscf.gto.ft_ao import ft_aopair as ft_aopair
from pyscf.pbc.df import ft_ao as ft_ao
from pyscf.pbc.df.df_jk import _format_dms as _format_dms
from pyscf.pbc.df.df_jk import _format_kpts_band as _format_kpts_band
from pyscf.pbc.df.df_jk import _format_jks as _format_jks
from pyscf.pbc.df.df_jk import _ewald_exxdiv_for_G0 as _ewald_exxdiv_for_G0
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.lib.kpts_helper import group_by_conj_pairs as group_by_conj_pairs
from pyscf.pbc.lib.kpts_helper import kk_adapted_iter as kk_adapted_iter
from pyscf.pbc.lib.kpts_helper import KPT_DIFF_TOL as KPT_DIFF_TOL
from pyscf.pbc.tools import k2gamma as k2gamma
from pyscf.pbc.df.incore import libpbc as libpbc

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbcgto = _gto_pbcgto
def _sub_kpts_idx(kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> Incomplete: ...
def get_j_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def _update_vj_(vj_kpts: Incomplete, Gpq: Incomplete, dms: _ArrayLike, coulG: Incomplete, weight: Incomplete = ...) -> Incomplete: ...
def get_j_for_bands(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def get_k_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., exxdiv: Incomplete = ...) -> Incomplete: ...
def get_k_for_bands(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., exxdiv: Incomplete = ...) -> Incomplete: ...
def _update_vk_(vk: Incomplete, Gpq: Incomplete, dms: _ArrayLike, wcoulG: Incomplete, kpti_idx: Incomplete, kptj_idx: Incomplete, swap_2e: Incomplete, k_to_compute: Incomplete, t_rev_pairs: Incomplete) -> None: ...
def _update_vk1_(vk: Incomplete, Gpq: Incomplete, dms: _ArrayLike, wcoulG: Incomplete, kpti_idx: Incomplete, kptj_idx: Incomplete, swap_2e: Incomplete, k_to_compute: Incomplete, t_rev_pairs: Incomplete) -> None: ...
def _update_vk_dmf(vk: Incomplete, Gpq: Incomplete, dmf: Incomplete, wcoulG: Incomplete, kpti_idx: Incomplete, kptj_idx: Incomplete, swap_2e: Incomplete, k_to_compute: Incomplete, t_rev_pairs: Incomplete) -> None: ...
def _update_vk1_dmf(vk: Incomplete, Gpq: Incomplete, dmf: Incomplete, wcoulG: Incomplete, kpti_idx: Incomplete, kptj_idx: Incomplete, swap_2e: Incomplete, k_to_compute: Incomplete, t_rev_pairs: Incomplete) -> None: ...
def _update_vk_fake_gamma(vk: Incomplete, Gpq: Incomplete, dmf: Incomplete, wcoulG: Incomplete, kpti_idx: Incomplete, kptj_idx: Incomplete, swap_2e: Incomplete, k_to_compute: Incomplete, t_rev_pairs: Incomplete) -> None: ...
def _mo_k2gamma(supmol: Incomplete, dm_factor: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, t_rev_pairs: Incomplete) -> tuple[_Array, _Array]: ...
def _gen_ft_kernel_fake_gamma(cell: pyscf.pbc.gto.cell.Cell, supmol: Incomplete, aosym: str = ...) -> Incomplete: ...
def get_jk(mydf: Incomplete, dm: _ArrayLike, hermi: int = ..., kpt: _ArrayLike = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., with_j: bool = ..., with_k: bool = ..., exxdiv: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
