# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libcgto: Incomplete
ANG_OF: int
NPRIM_OF: int
NCTR_OF: int
KAPPA_OF: int
PTR_EXP: int
PTR_COEFF: int
BAS_SLOTS: int
NGRIDS: int
PTR_GRIDS: int
def getints(intor_name: str, atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, shls_slice: Sequence[int] | None = ..., comp: int | None = ..., hermi: int = ..., aosym: str = ..., ao_loc: _ArrayLike | None = ..., cintopt: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def _get_intor_and_comp(intor_name: Incomplete, comp: int | None = ...) -> tuple[str, Incomplete]: ...
_INTOR_FUNCTIONS: Incomplete
def getints2c(intor_name: str, atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, shls_slice: Sequence[int] | None = ..., comp: int = ..., hermi: int = ..., ao_loc: _ArrayLike | None = ..., cintopt: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def getints3c(intor_name: str, atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, shls_slice: Sequence[int] | None = ..., comp: int = ..., aosym: str = ..., ao_loc: _ArrayLike | None = ..., cintopt: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def getints4c(intor_name: str, atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, shls_slice: Sequence[int] | None = ..., comp: int = ..., aosym: str = ..., ao_loc: _ArrayLike | None = ..., cintopt: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def getints_by_shell(intor_name: str, shls: Sequence[int], atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, comp: int = ...) -> _Array: ...
def make_loc(bas: _ArrayLike, key: Incomplete) -> _Array: ...
def make_cintopt(atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, intor: Incomplete) -> Incomplete: ...
def _stand_sym_code(sym: int | str) -> str: ...
def ascint3(intor_name: str) -> str: ...

class _cintoptHandler(Incomplete):
    ...
