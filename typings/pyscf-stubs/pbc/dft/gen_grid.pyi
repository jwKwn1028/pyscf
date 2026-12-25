# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.dft.gen_grid
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.pbc.gto.cell

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc.gto import eval_gto as _eval_gto_pbc_eval_gto
from pyscf import dft as dft
from pyscf.pbc.gto.cell import get_uniform_grids as get_uniform_grids
from pyscf.pbc.gto.cell import get_uniform_grids as _get_uniform_grids_gen_uniform_grids
from pyscf.dft.gen_grid import sg1_prune as sg1_prune
from pyscf.dft.gen_grid import nwchem_prune as nwchem_prune
from pyscf.dft.gen_grid import treutler_prune as treutler_prune
from pyscf.dft.gen_grid import stratmann as stratmann
from pyscf.dft.gen_grid import original_becke as original_becke
from pyscf.dft.gen_grid import gen_atomic_grids as gen_atomic_grids
from pyscf.gto.eval_gto import BLKSIZE as BLKSIZE
from pyscf.gto.eval_gto import NBINS as NBINS
from pyscf.gto.eval_gto import CUTOFF as CUTOFF

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbc_eval_gto = _eval_gto_pbc_eval_gto
gen_uniform_grids = _get_uniform_grids_gen_uniform_grids
libpbc: Incomplete
def make_mask(cell: pyscf.pbc.gto.cell.Cell, coords: _ArrayLike, relativity: int | bool = ..., shls_slice: Sequence[int] | None = ..., cutoff: float | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
def get_becke_grids(cell: pyscf.pbc.gto.cell.Cell, atom_grid: Incomplete = ..., radi_method: Incomplete = ..., level: Incomplete = ..., prune: Incomplete = ...) -> Incomplete: ...
def _get_becke_grids(cell: pyscf.pbc.gto.cell.Cell, atom_grid: Incomplete = ..., radi_method: Incomplete = ..., level: Incomplete = ..., prune: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, _Array]: ...
gen_becke_grids = get_becke_grids

class UniformGrids(pyscf.lib.misc.StreamObject):
    cutoff: Incomplete
    _weights: Incomplete
    _coords: Incomplete
    non0tab: _Array | None
    _mesh: Incomplete
    stdout: Incomplete
    cell: pyscf.pbc.gto.cell.Cell
    _keys: set[Any]
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell) -> None: ...
    @property
    def mesh(self) -> Incomplete: ...
    @mesh.setter
    def mesh(self, value: Incomplete) -> None: ...
    @property
    def coords(self) -> Incomplete: ...
    @coords.setter
    def coords(self, value: Incomplete) -> None: ...
    @property
    def weights(self) -> _Array | Any: ...
    @weights.setter
    def weights(self, value: Incomplete) -> None: ...
    @property
    def size(self) -> Incomplete: ...
    def build(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., with_non0tab: bool = ...) -> Self: ...
    def reset(self, cell: pyscf.pbc.gto.cell.Cell | None = ...) -> Self: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def kernel(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., with_non0tab: bool = ...) -> tuple[Incomplete, Incomplete]: ...
    def make_mask(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., coords: _ArrayLike | None = ..., relativity: int | bool = ..., shls_slice: Sequence[int] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...

class BeckeGrids(pyscf.dft.gen_grid.Grids):
    cell: pyscf.pbc.gto.cell.Cell
    atm_idx: Incomplete
    quadrature_weights: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell) -> None: ...
    def build(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., with_non0tab: bool = ...) -> Self: ...
    def make_mask(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., coords: _ArrayLike | None = ..., relativity: int | bool = ..., shls_slice: Sequence[int] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
AtomicGrids = BeckeGrids
