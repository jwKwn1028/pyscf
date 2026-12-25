# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.cc.rccsdt
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.cc import rccsdt as rccsdt
from pyscf.cc.rccsdt import _einsum as _einsum
from pyscf.cc.rccsdt import t3_spin_summation_inplace_ as t3_spin_summation_inplace_
from pyscf.cc.rccsdt import update_t1_fock_eris as update_t1_fock_eris
from pyscf.cc.rccsdt import intermediates_t1t2 as intermediates_t1t2
from pyscf.cc.rccsdt import compute_r1r2 as compute_r1r2
from pyscf.cc.rccsdt import r1r2_divide_e_ as r1r2_divide_e_
from pyscf.cc.rccsdt import intermediates_t3 as intermediates_t3
from pyscf.cc.rccsdt import _PhysicistsERIs as _PhysicistsERIs
from pyscf.cc.rccsdt import _IMDS as _IMDS

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

_libccsdt: Incomplete
def t3_spin_summation(A: Incomplete, B: Incomplete, nocc3: Incomplete, nvir: int, pattern: Incomplete, alpha: Incomplete = ..., beta: Incomplete = ...) -> Incomplete: ...
def t3_perm_symmetrize_inplace_(A: Incomplete, nocc: int | Sequence[int], nvir: int, alpha: Incomplete = ..., beta: Incomplete = ...) -> Incomplete: ...
def purify_tamps_(r: Incomplete) -> Incomplete: ...
def r1r2_add_t3_(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, r1: _ArrayLike, r2: _ArrayLike, t3: Incomplete) -> tuple[Incomplete, Incomplete]: ...
def intermediates_t3_add_t3(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, t3: Incomplete) -> Incomplete: ...
def compute_r3(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, t2: _ArrayLike, t3: Incomplete) -> _Array: ...
def r3_divide_e_(mycc: pyscf.cc.ccsd.CCSDBase, r3: Incomplete, mo_energy: _ArrayLike) -> Incomplete: ...
def update_amps_rccsdt_(mycc: pyscf.cc.ccsd.CCSDBase, tamps: Incomplete, eris: Incomplete) -> list[Any]: ...

class RCCSDT(pyscf.cc.rccsdt.RCCSDT):
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def update_amps_(self, tamps: Incomplete, eris: Incomplete) -> list[Any]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def ccsd(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
