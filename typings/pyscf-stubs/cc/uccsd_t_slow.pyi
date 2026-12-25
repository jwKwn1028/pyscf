# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias

from pyscf import lib as lib
from pyscf.cc import uccsd as uccsd

_ArrayLike: TypeAlias = ArrayLike

def kernel(mcc: Incomplete, eris: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ...) -> Incomplete: ...
