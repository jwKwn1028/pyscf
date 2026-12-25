# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib

_Array: TypeAlias = NDArray[Any]

def _take_4d(a: Incomplete, indices: Incomplete) -> _Array: ...
def _takebak_4d(out: _Array, a: Incomplete, indices: Incomplete) -> Incomplete: ...
def _take_5d(a: Incomplete, indices: Incomplete) -> _Array: ...
def _takebak_5d(out: _Array, a: Incomplete, indices: Incomplete) -> Incomplete: ...
