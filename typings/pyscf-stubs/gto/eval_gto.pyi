# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.gto.moleintor import make_loc as make_loc

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

BLKSIZE: int
NBINS: int
CUTOFF: float
libcgto: Incomplete
def eval_gto(mol: pyscf.gto.mole.MoleBase, eval_name: str, coords: _ArrayLike, comp: int | None = ..., shls_slice: Sequence[int] | None = ..., non0tab: _ArrayLike | None = ..., ao_loc: _ArrayLike | None = ..., cutoff: float | None = ..., out: _Array | None = ...) -> _Array: ...
def make_screen_index(mol: pyscf.gto.mole.MoleBase, coords: _ArrayLike, shls_slice: Sequence[int] | None = ..., cutoff: float = ..., blksize: int = ...) -> _Array: ...
def _get_intor_and_comp(mol: pyscf.gto.mole.MoleBase, eval_name: Incomplete, comp: int | None = ...) -> tuple[Incomplete, Incomplete]: ...
_GTO_EVAL_FUNCTIONS: Incomplete
