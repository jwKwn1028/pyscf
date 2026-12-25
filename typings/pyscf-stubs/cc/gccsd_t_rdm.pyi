# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.cc.ccsd

from pyscf import lib as lib
from pyscf.cc import gccsd_rdm as gccsd_rdm

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _gamma1_intermediates(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, eris: Incomplete = ...) -> tuple[_Array, Incomplete, Incomplete, _Array]: ...
def _gamma2_intermediates(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, eris: Incomplete = ...) -> Incomplete: ...
def make_rdm1(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, eris: Incomplete = ..., ao_repr: bool = ...) -> Incomplete: ...
def make_rdm2(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, eris: Incomplete = ...) -> _Array: ...
