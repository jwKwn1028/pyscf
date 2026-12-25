# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib
from pyscf import ao2mo as ao2mo
from pyscf.cc import ccsd_rdm as ccsd_rdm
from pyscf.grad import ccsd as _ccsd_ccsd_grad
from pyscf.grad.mp2 import has_frozen_orbitals as has_frozen_orbitals

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

ccsd_grad = _ccsd_ccsd_grad
def kernel(cc: Incomplete, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, eris: Incomplete = ...) -> _Array: ...
def index_frozen_active(cc: Incomplete) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
def _gamma1_intermediates(cc: Incomplete, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike) -> tuple[_Array, Incomplete, _Array, _Array]: ...
def _gamma2_intermediates(cc: Incomplete, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike) -> Incomplete: ...

class _ERIS:
    fock: _Array
    mo_coeff: Incomplete
    vooo: Incomplete
    voov: Incomplete
    vvoo: Incomplete
    vvov: Incomplete
    vovv: Incomplete
    vvvo: Incomplete
    vvvv: Incomplete
    ovvv: Incomplete
    ovvo: Incomplete
    ovov: Incomplete
    oovv: Incomplete
    oovo: Incomplete
    ovoo: Incomplete
    ooov: Incomplete
    oooo: Incomplete
    def __init__(self, cc: Incomplete, mo_coeff: _ArrayLike) -> None: ...
