# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libao2mo: Incomplete
def restore(symmetry: int | str, eri: _ArrayLike, norb: int, tao: Incomplete = ...) -> _Array | Any: ...
def _convert(origsym: Incomplete, targetsym: Incomplete, eri: Incomplete, norb: int) -> _Array: ...
def _stand_sym_code(sym: Incomplete) -> Incomplete: ...

class load:
    feri: Incomplete
    dataname: str
    eri: Incomplete
    def __init__(self, eri: Incomplete, dataname: str = ...) -> None: ...
    def __enter__(self) -> Incomplete: ...
    def __exit__(self, type: object, value: object, traceback: object) -> None: ...
