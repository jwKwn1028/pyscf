# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell

from pyscf import lib as lib
from pyscf.gto import moleintor as moleintor
from pyscf.gto.eval_gto import _get_intor_and_comp as _get_intor_and_comp
from pyscf.gto.eval_gto import BLKSIZE as BLKSIZE
from pyscf.pbc.gto import _pbcintor as _pbcintor
from pyscf.gto.mole import extract_pgto_params as extract_pgto_params
from pyscf.gto.mole import ANG_OF as ANG_OF

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

EXTRA_PREC: float
libpbc: Incomplete
def eval_gto(cell: pyscf.pbc.gto.cell.Cell, eval_name: str, coords: _ArrayLike, comp: int | None = ..., kpts: _ArrayLike | None = ..., kpt: _ArrayLike | None = ..., shls_slice: Sequence[int] | None = ..., non0tab: _ArrayLike | None = ..., ao_loc: _ArrayLike | None = ..., cutoff: float | None = ..., out: _Array | None = ..., Ls: _ArrayLike | None = ..., rcut: float | None = ...) -> _Array: ...
pbc_eval_gto = eval_gto
def _estimate_rcut(cell: pyscf.pbc.gto.cell.Cell, deriv: int = ...) -> float: ...
def get_lattice_Ls(cell: pyscf.pbc.gto.cell.Cell, nimgs: Incomplete = ..., rcut: float | None = ..., dimension: Incomplete = ..., discard: bool = ...) -> _Array: ...
