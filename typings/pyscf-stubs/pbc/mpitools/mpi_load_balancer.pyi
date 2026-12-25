# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias

_Array: TypeAlias = NDArray[Any]

def enum(**enums: Any) -> Incomplete: ...
tags: Incomplete

class load_balancer:
    curr_block: Incomplete
    BLKSIZE: Incomplete
    COMM: Incomplete
    size: Incomplete
    rank: Incomplete
    outblocks: _Array
    nindices: Incomplete
    working: Incomplete
    def __init__(self, BLKSIZE: Incomplete) -> None: ...
    def set_ranges(self, inindices: Incomplete, BLKSIZE: Incomplete = ...) -> None: ...
    def master(self) -> None: ...
    def slave_set(self) -> tuple[bool, Incomplete]: ...
    def get_blocks_from_data(self, data: Incomplete) -> Incomplete: ...
    def slave_finished(self) -> None: ...
