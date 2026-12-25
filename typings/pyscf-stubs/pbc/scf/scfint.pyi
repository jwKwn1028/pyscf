# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell

from pyscf.pbc import gto as _gto_pgto

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pgto = _gto_pgto
def get_hcore(cell: pyscf.pbc.gto.cell.Cell, kpt: _ArrayLike | None = ...) -> _Array: ...
def get_int1e_cross(intor: Incomplete, cell1: Incomplete, cell2: Incomplete, kpt: _ArrayLike | None = ..., comp: int = ...) -> Incomplete: ...
def get_int1e(intor: Incomplete, cell: pyscf.pbc.gto.cell.Cell, kpt: _ArrayLike | None = ...) -> _Array: ...
def get_ovlp(cell: pyscf.pbc.gto.cell.Cell, kpt: _ArrayLike | None = ...) -> _Array: ...
def get_t(cell: pyscf.pbc.gto.cell.Cell, kpt: _ArrayLike | None = ...) -> _Array: ...
