# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias

from pyscf.lib import logger as logger
from pyscf.lib import misc as misc
from pyscf.lib import numpy_helper as numpy_helper

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

INCORE_SIZE: int
BLOCK_SIZE: int
def restore(filename: Incomplete) -> DIIS: ...

class DIIS:
    _err_vec_touched: Incomplete
    _xprev: Incomplete
    _H: _Array | None
    _head: Incomplete
    _bookkeep: Incomplete
    _buffer: dict[Any, Any]
    _diisfile: Incomplete
    filename: Incomplete
    incore: Incomplete
    min_space: Incomplete
    space: int
    stdout: Incomplete
    verbose: Incomplete
    def __init__(self, dev: Incomplete = ..., filename: Incomplete = ..., incore: Incomplete = ...) -> None: ...
    def _store(self, key: Incomplete, value: Incomplete) -> None: ...
    def push_err_vec(self, xerr: Incomplete) -> None: ...
    def push_vec(self, x: Incomplete) -> None: ...
    def get_err_vec(self, idx: Incomplete) -> Incomplete: ...
    def get_vec(self, idx: Incomplete) -> Incomplete: ...
    def get_num_vec(self) -> int: ...
    def update(self, x: _ArrayLike, xerr: _ArrayLike | None = ...) -> _Array: ...
    def extrapolate(self, nd: Incomplete = ...) -> _Array | Any: ...
    def restore(self, filename: Incomplete, inplace: bool = ...) -> Self: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
