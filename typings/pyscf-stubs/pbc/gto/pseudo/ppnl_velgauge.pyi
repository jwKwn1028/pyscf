# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc import gto as _gto_pgto
from pyscf.pbc.df.ft_ao import estimate_rcut as estimate_rcut
from pyscf.pbc.df.ft_ao import ExtendedMole as ExtendedMole
from pyscf.pbc.df.ft_ao import _RangeSeparatedCell as _RangeSeparatedCell
from pyscf.pbc.gto.pseudo.pp_int import fake_cell_vnl as fake_cell_vnl
from pyscf.pbc.tools import k2gamma as k2gamma

_ArrayLike: TypeAlias = ArrayLike

pgto = _gto_pgto
RCUT_THRESHOLD: float
KECUT_THRESHOLD: float
libpbc: Incomplete
def get_gth_pp_nl_velgauge(cell: pyscf.pbc.gto.cell.Cell, q: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., vgppnl_helper: Incomplete = ...) -> Incomplete: ...
def get_gth_pp_nl_velgauge_commutator(cell: pyscf.pbc.gto.cell.Cell, q: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., vgppnl_helper: Incomplete = ...) -> Incomplete: ...
def prepare_ppnl_ft_data(cell: pyscf.pbc.gto.cell.Cell, fakecell: Incomplete, hl_idx: int, hl_blocks: list[Any], kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, intor: str, origin: Incomplete = ..., comp: int = ...) -> tuple[tuple[int, int, int, int], Incomplete, pyscf.pbc.gto.cell.Cell]: ...
def ft_aopair_kpts_kern(cell: pyscf.pbc.gto.cell.Cell, aosym: str = ..., kptjs: Incomplete = ..., intor: str = ..., comp: int = ..., bvk_kmesh: Incomplete = ..., origin: Incomplete = ...) -> Incomplete: ...

class VelGaugePPNLHelper:
    hl_dims: Incomplete
    hl_max: Incomplete
    ft_data: dict[Any, Any]
    comm_intors: Incomplete
    intors: Incomplete
    hl_blocks: Incomplete
    fakecell: Incomplete
    origin: Incomplete
    cell: pyscf.pbc.gto.cell.Cell
    nkpts: Incomplete
    kpts: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., intors: Incomplete = ..., hl_max: Incomplete = ..., origin: Incomplete = ...) -> None: ...
    def build(self) -> None: ...
    def int_vnl_ft(self, Gv: Incomplete, q: Incomplete = ..., rc: bool = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
