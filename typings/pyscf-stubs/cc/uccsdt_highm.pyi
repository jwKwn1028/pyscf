# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.cc.uccsdt
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf.cc import uccsdt as uccsdt
from pyscf.cc.rccsdt import _einsum as _einsum
from pyscf.cc.uccsdt import update_t1_fock_eris_uhf as update_t1_fock_eris_uhf
from pyscf.cc.uccsdt import intermediates_t1t2_uhf as intermediates_t1t2_uhf
from pyscf.cc.uccsdt import compute_r1r2_uhf as compute_r1r2_uhf
from pyscf.cc.uccsdt import antisymmetrize_r2_uhf_ as antisymmetrize_r2_uhf_
from pyscf.cc.uccsdt import r1r2_divide_e_uhf_ as r1r2_divide_e_uhf_
from pyscf.cc.uccsdt import intermediates_t3_uhf as intermediates_t3_uhf
from pyscf.cc.uccsdt import _PhysicistsERIs as _PhysicistsERIs
from pyscf.cc.uccsdt import _IMDS as _IMDS

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def r1r2_add_t3_uhf_(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, r1: _ArrayLike, r2: _ArrayLike, t3: Incomplete) -> tuple[list[Any], list[Any]]: ...
def intermediates_t3_add_t3_uhf(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, t3: Incomplete) -> Incomplete: ...
def compute_r3_uhf(mycc: pyscf.cc.ccsd.CCSDBase, imds: Incomplete, t2: _ArrayLike, t3: Incomplete) -> list[Any]: ...
def antisymmetrize_r3_uhf_(r3: Incomplete) -> Incomplete: ...
def r3_divide_e_uhf_(mycc: pyscf.cc.ccsd.CCSDBase, r3: Incomplete, mo_energy: _ArrayLike) -> Incomplete: ...
def update_amps_uccsdt_(mycc: pyscf.cc.ccsd.CCSDBase, tamps: Incomplete, eris: Incomplete) -> list[Any]: ...

class UCCSDT(pyscf.cc.uccsdt.UCCSDT):
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def update_amps_(self, tamps: Incomplete, eris: Incomplete) -> list[Any]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def ccsd(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
