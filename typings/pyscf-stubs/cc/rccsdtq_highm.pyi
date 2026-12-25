# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.cc.rccsdtq
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.cc import rccsdtq as rccsdtq
from pyscf.cc.rccsdt import _einsum as _einsum
from pyscf.cc.rccsdt import t3_spin_summation_inplace_ as t3_spin_summation_inplace_
from pyscf.cc.rccsdt import update_t1_fock_eris as update_t1_fock_eris
from pyscf.cc.rccsdt import intermediates_t1t2 as intermediates_t1t2
from pyscf.cc.rccsdt import compute_r1r2 as compute_r1r2
from pyscf.cc.rccsdt import r1r2_divide_e_ as r1r2_divide_e_
from pyscf.cc.rccsdt import intermediates_t3 as intermediates_t3
from pyscf.cc.rccsdt import _PhysicistsERIs as _PhysicistsERIs
from pyscf.cc.rccsdt_highm import t3_spin_summation as t3_spin_summation
from pyscf.cc.rccsdt_highm import t3_perm_symmetrize_inplace_ as t3_perm_symmetrize_inplace_
from pyscf.cc.rccsdt_highm import purify_tamps_ as purify_tamps_
from pyscf.cc.rccsdt_highm import r1r2_add_t3_ as r1r2_add_t3_
from pyscf.cc.rccsdt_highm import intermediates_t3_add_t3 as intermediates_t3_add_t3
from pyscf.cc.rccsdt_highm import compute_r3 as compute_r3
from pyscf.cc.rccsdt_highm import r3_divide_e_ as r3_divide_e_
from pyscf.cc.rccsdtq import t4_project_1_minus_p4_p31_inplace_ as t4_project_1_minus_p4_p31_inplace_
from pyscf.cc.rccsdtq import t4_add_ as t4_add_
from pyscf.cc.rccsdtq import _IMDS as _IMDS

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

_libccsdt: Incomplete
def t4_spin_summation(A: Incomplete, B: Incomplete, nocc4: Incomplete, nvir: int, pattern: Incomplete, alpha: Incomplete = ..., beta: Incomplete = ...) -> Incomplete: ...
def t4_perm_symmetrize_inplace_(A: Incomplete, nocc: int | Sequence[int], nvir: int, alpha: Incomplete = ..., beta: Incomplete = ...) -> Incomplete: ...
def eijkl_division_(A: Incomplete, eia: Incomplete, nocc: int | Sequence[int], nvir: int) -> Incomplete: ...
def r2_add_t4_(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, r2: _ArrayLike, t4: Incomplete) -> Incomplete: ...
def r3_add_t4_(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, r3: Incomplete, t4: Incomplete) -> Incomplete: ...
def intermediates_t4(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, t2: _ArrayLike, t3: Incomplete, t4: Incomplete) -> Incomplete: ...
def compute_r4(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, t2: _ArrayLike, t3: Incomplete, t4: Incomplete) -> _Array: ...
def r4_divide_e_(mycc: pyscf.cc.ccsd.CCSDBase, r4: Incomplete, mo_energy: _ArrayLike) -> Incomplete: ...
def update_amps_rccsdtq_(mycc: pyscf.cc.ccsd.CCSDBase, tamps: Incomplete, eris: Incomplete) -> list[Any]: ...

class RCCSDTQ(pyscf.cc.rccsdtq.RCCSDTQ):
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def update_amps_(self, tamps: Incomplete, eris: Incomplete) -> list[Any]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def ccsd(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
