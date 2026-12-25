# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole
import pyscf.lib.misc
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.scf import _vhf as _vhf
from pyscf.pbc.df import ft_ao as ft_ao
from pyscf.pbc import gto as _gto_pbcgto
from pyscf.pbc.gto.pseudo import pp_int as pp_int
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.lib.kpts_helper import unique as unique
from pyscf.pbc.tools import k2gamma as k2gamma
from pyscf.pbc.tools import pbc as _pbc_pbctools
from pyscf.pbc.gto import _pbcintor as _pbcintor

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbcgto = _gto_pbcgto
pbctools = _pbc_pbctools
RCUT_THRESHOLD: float
KECUT_THRESHOLD: float
LOG_ADJUST: int
libpbc: Incomplete
def verify_cint_backend() -> None: ...
def make_auxcell(cell: pyscf.pbc.gto.cell.Cell, auxbasis: Incomplete = ...) -> pyscf.gto.mole.MoleBase: ...
make_auxmol = make_auxcell
def format_aux_basis(cell: pyscf.pbc.gto.cell.Cell, auxbasis: str = ...) -> pyscf.gto.mole.MoleBase: ...
def aux_e2(cell: pyscf.pbc.gto.cell.Cell, auxcell_or_auxbasis: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., kptij_lst: Incomplete = ..., shls_slice: Sequence[int] | None = ..., **kwargs: Any) -> Incomplete: ...
def wrap_int3c(cell: pyscf.pbc.gto.cell.Cell, auxcell: Incomplete, intor: str = ..., aosym: str = ..., comp: int = ..., kptij_lst: Incomplete = ..., cintopt: Incomplete = ..., pbcopt: Incomplete = ...) -> Incomplete: ...
def fill_2c2e(cell: pyscf.pbc.gto.cell.Cell, auxcell_or_auxbasis: Incomplete, intor: str = ..., hermi: int = ..., kpt: _ArrayLike = ...) -> Incomplete: ...
def _get_cache_size(cell: pyscf.pbc.gto.cell.Cell, intor: Incomplete) -> Incomplete: ...
def estimate_rcut(cell: pyscf.pbc.gto.cell.Cell, auxcell: Incomplete, precision: float | None = ...) -> Incomplete: ...
def _conc_locs(ao_loc1: Incomplete, ao_loc2: Incomplete) -> _Array: ...
def aux_e2_sum_auxbas(cell: pyscf.pbc.gto.cell.Cell, auxcell_or_auxbasis: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., kptij_lst: Incomplete = ..., shls_slice: Sequence[int] | None = ..., **kwargs: Any) -> Incomplete: ...
def wrap_int3c_sum_auxbas(cell: pyscf.pbc.gto.cell.Cell, auxcell: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., kptij_lst: Incomplete = ..., cintopt: Incomplete = ..., pbcopt: Incomplete = ..., neighbor_list: Incomplete = ...) -> Incomplete: ...
def int3c1e_nuc_grad(cell: pyscf.pbc.gto.cell.Cell, auxcell: Incomplete, dm: _ArrayLike, intor: str = ..., aosym: str = ..., comp: int = ..., kptij_lst: Incomplete = ..., shls_slice: Sequence[int] | None = ..., **kwargs: Any) -> Incomplete: ...
def wrap_int3c1e_nuc_grad(cell: pyscf.pbc.gto.cell.Cell, auxcell: Incomplete, dm: _ArrayLike, intor: str = ..., aosym: str = ..., comp: int = ..., kptij_lst: Incomplete = ..., cintopt: Incomplete = ..., pbcopt: Incomplete = ..., neighbor_list: Incomplete = ...) -> Incomplete: ...

class Int3cBuilder(pyscf.lib.misc.StreamObject):
    _keys: set[Any]
    direct_scf_tol: Incomplete
    ke_cutoff: Incomplete
    supmol: Incomplete
    bvk_kmesh: _Array | None
    rs_cell: Incomplete
    kpts: _Array
    max_memory: Incomplete
    stdout: Incomplete
    auxcell: Incomplete
    cell: pyscf.pbc.gto.cell.Cell
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, auxcell: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> None: ...
    def reset(self, cell: pyscf.pbc.gto.cell.Cell | None = ...) -> Self | Any: ...
    def build(self) -> Self | Any: ...
    def gen_int3c_kernel(self, intor: str = ..., aosym: str = ..., comp: int | None = ..., j_only: bool = ..., reindex_k: Incomplete = ..., rs_auxcell: Incomplete = ..., auxcell: Incomplete = ..., supmol: Incomplete = ..., return_complex: bool = ...) -> Incomplete: ...
    def get_q_cond(self, supmol: Incomplete = ...) -> Incomplete: ...
