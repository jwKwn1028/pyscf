# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.cc.ccsd

from pyscf.cc import ccsd_rdm as ccsd_rdm

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _gamma1_intermediates(cc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike) -> tuple[_Array, _Array, _Array, _Array]: ...
def _gamma2_intermediates(cc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike) -> Incomplete: ...
def make_rdm1(cc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike) -> _Array: ...
def make_rdm2(cc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, d1: Incomplete = ..., d2: Incomplete = ...) -> _Array: ...
