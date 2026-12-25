# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]

INT_MAX: int
BLKSIZE: int
mpi: Incomplete
comm: Incomplete
size: int
rank: int
SCALE_PRANGE_STEP: bool
def bcast(buf: Incomplete, root: Incomplete = ...) -> _Array: ...
def bcast_dict(buf: Incomplete, root: Incomplete = ...) -> Incomplete: ...
def reduce(sendbuf: Incomplete, root: Incomplete = ..., op: Incomplete = ...) -> _Array: ...
def allreduce(sendbuf: Incomplete, root: Incomplete = ..., op: Incomplete = ...) -> _Array: ...
def allreduce_safe_inplace(array: Incomplete) -> Incomplete: ...
def barrier() -> None: ...
def nrange(start: Incomplete, stop: Incomplete = ..., step: Incomplete = ...) -> Incomplete: ...
def prange(start: Incomplete, stop: Incomplete, step: Incomplete) -> Incomplete: ...
