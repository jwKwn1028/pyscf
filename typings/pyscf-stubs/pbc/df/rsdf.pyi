# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.pbc.df.df
import pyscf.pbc.df.rsdf_builder
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.numpy_helper import zdotCN as zdotCN
from pyscf.lib import parameters as _parameters_param
from pyscf.pbc.df.df import GDF as GDF
from pyscf.pbc.df import aft as aft
from pyscf.pbc.df import aft_jk as aft_jk
from pyscf.pbc.df import ft_ao as ft_ao
from pyscf.pbc.df import rsdf_helper as rsdf_helper
from pyscf.pbc.df import rsdf_builder as rsdf_builder
from pyscf.pbc.df import gdf_builder as gdf_builder
from pyscf.pbc.df.incore import Int3cBuilder as Int3cBuilder
from pyscf.df.outcore import _guess_shell_ranges as _guess_shell_ranges
from pyscf.pbc.tools import k2gamma as k2gamma
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.lib.kpts_helper import member as member
from pyscf.pbc.lib.kpts_helper import unique as unique
from pyscf.pbc.lib.kpts_helper import members_with_wrap_around as members_with_wrap_around
from pyscf.df.addons import make_auxmol as make_auxmol

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

param = _parameters_param
def get_aux_chg(auxcell: Incomplete) -> Incomplete: ...

class RSGDF(pyscf.pbc.df.df.GDF):
    j2c_eig_always: Incomplete
    precision_j2c: float
    mesh_j2c: Incomplete
    omega_j2c: float
    mesh_compact: Incomplete
    ke_cutoff: Incomplete
    omega: Incomplete
    _omega_min: float
    npw_max: Incomplete
    precision_G: Incomplete
    precision_R: Incomplete
    use_bvk: Incomplete
    auxcell: Incomplete
    kpts_band: Incomplete
    _cderi: Incomplete
    _j_only: Incomplete
    def weighted_coulG(self, kpt: _ArrayLike = ..., exx: bool = ..., mesh: Incomplete = ..., omega: float | None = ...) -> Incomplete: ...
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def _rs_build(self) -> None: ...
    def _kpts_build(self, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> None: ...
    def _gdf_build(self, j_only: Incomplete = ..., with_j3c: bool = ...) -> None: ...
    def build(self, j_only: Incomplete = ..., with_j3c: bool = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Self: ...

class _RSGDFBuilder(pyscf.pbc.df.rsdf_builder._RSGDFBuilder):
    linear_dep_threshold: Incomplete
    j2c_eig_always: Incomplete
    supmol_ft: Incomplete
    ke_cutoff: Incomplete
    omega: Incomplete
    mesh: Incomplete
    eta: Incomplete
    rs_cell: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, auxcell: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ...) -> None: ...
    def build(self, omega: float | None = ...) -> Self: ...
    def get_2c2e(self, uniq_kpts: Incomplete) -> Incomplete: ...
    def outcore_auxe2(self, cderi_file: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., kptij_lst: Incomplete = ..., j_only: bool = ..., dataname: str = ..., shls_slice: Sequence[int] | None = ...) -> pyscf.lib.misc.H5TmpFile: ...
    def weighted_ft_ao(self, kpt: _ArrayLike) -> tuple[_Array, _Array]: ...
    def gen_j3c_loader(self, h5group: Incomplete, kpt: _ArrayLike, kpt_ij_idx: Incomplete, ijlst_mapping: Incomplete, aosym: Incomplete) -> Incomplete: ...
    def make_j3c(self, cderi_file: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., j_only: bool = ..., dataname: str = ..., shls_slice: Sequence[int] | None = ..., kptij_lst: Incomplete = ...) -> Self: ...
RSDF = RSGDF
