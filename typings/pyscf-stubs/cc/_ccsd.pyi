# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libcc: Incomplete
def make_tau(t2: _ArrayLike, t1a: _ArrayLike, t1b: _ArrayLike, fac: float = ..., out: _Array | None = ...) -> _Array: ...
