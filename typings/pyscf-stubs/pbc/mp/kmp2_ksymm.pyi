# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.mp.mp2
import pyscf.pbc.mp.kmp2

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib.parameters import LARGE_DENOM as LARGE_DENOM
from pyscf.pbc.mp import kmp2 as kmp2
from pyscf.pbc import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

WITH_T2: bool
def kernel(mp: pyscf.mp.mp2.MP2Base, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, verbose: int | pyscf.lib.logger.Logger = ..., with_t2: Incomplete = ...) -> tuple[_Array, Incomplete]: ...
def kernel_with_t2(mp: pyscf.mp.mp2.MP2Base, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, verbose: int | pyscf.lib.logger.Logger = ..., with_t2: Incomplete = ...) -> tuple[_Array, Incomplete]: ...
def make_rdm1(mp: pyscf.mp.mp2.MP2Base, t2: _ArrayLike | None = ..., kind: str = ...) -> list[Any]: ...
def make_t2_for_rdm1(mp: pyscf.mp.mp2.MP2Base) -> _Array: ...
def _gamma1_intermediates(mp: pyscf.mp.mp2.MP2Base, t2: _ArrayLike | None = ...) -> tuple[_Array, _Array]: ...

class KsymAdaptedKMP2(pyscf.pbc.mp.kmp2.KMP2):
    e_corr_os: Incomplete
    e_corr_ss: Incomplete
    t2: Incomplete
    e_hf: Incomplete
    def kernel(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., with_t2: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
    def make_rdm2(self) -> Incomplete: ...
    def make_rdm1(self, t2: _ArrayLike | None = ..., kind: str = ...) -> list[Any]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
KRMP2 = KsymAdaptedKMP2
KMP2 = KsymAdaptedKMP2
