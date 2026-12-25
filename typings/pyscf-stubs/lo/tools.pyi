# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias

_Array: TypeAlias = NDArray[Any]

def findiff_grad(func: Incomplete, x: Incomplete, delta: Incomplete = ...) -> _Array: ...
def findiff_hess(fgrad: Incomplete, x: Incomplete, delta: Incomplete = ...) -> _Array: ...
