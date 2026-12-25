# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _pivoted_cholesky_wrapper(A: Incomplete, tol: float, lower: Incomplete) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def pivoted_cholesky(A: _ArrayLike, tol: float = ..., lower: bool = ...) -> tuple[_Array, _Array, int]: ...
def pivoted_cholesky_python(A: Incomplete, tol: float = ..., lower: Incomplete = ...) -> tuple[_Array, _Array, int]: ...
