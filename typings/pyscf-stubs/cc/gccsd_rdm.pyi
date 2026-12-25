# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.cc.ccsd

from pyscf import lib as lib
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _gamma1_intermediates(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike) -> tuple[_Array, Incomplete, Incomplete, _Array]: ...
def _gamma2_intermediates(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike) -> Incomplete: ...
def make_rdm1(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, ao_repr: bool = ..., with_frozen: bool = ..., with_mf: bool = ...) -> Incomplete: ...
def make_rdm2(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, ao_repr: bool = ..., with_frozen: bool = ..., with_dm1: bool = ...) -> _Array: ...
def _make_rdm1(mycc: pyscf.cc.ccsd.CCSDBase, d1: Incomplete, with_frozen: bool = ..., ao_repr: bool = ..., with_mf: bool = ...) -> Incomplete: ...
def _make_rdm2(mycc: pyscf.cc.ccsd.CCSDBase, d1: Incomplete, d2: Incomplete, with_dm1: bool = ..., with_frozen: bool = ..., ao_repr: bool = ...) -> _Array: ...
