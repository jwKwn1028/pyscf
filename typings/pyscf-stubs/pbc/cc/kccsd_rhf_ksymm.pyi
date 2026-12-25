# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.gto.mole
import pyscf.pbc.cc.kccsd_rhf
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc.lib import ktensor as ktensor
from pyscf.pbc.lib.kpts import MORotationMatrix as MORotationMatrix
from pyscf.pbc.lib.kpts import KQuartets as KQuartets
from pyscf.pbc.df.df import GDF as GDF
from pyscf.pbc.df.rsdf import RSGDF as RSGDF
from pyscf.pbc.mp.kmp2 import get_nocc as get_nocc
from pyscf.pbc.mp.kmp2 import padded_mo_coeff as padded_mo_coeff
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx
from pyscf.pbc.cc import kintermediates_rhf_ksymm as _kintermediates_rhf_ksymm_imdk
from pyscf.pbc.cc.kccsd_rhf import RCCSD as RCCSD
from pyscf.pbc.cc.kccsd_rhf import _get_epq as _get_epq
from pyscf.pbc.cc.kccsd_rhf import _init_df_eris as _init_df_eris
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

imdk = _kintermediates_rhf_ksymm_imdk
def update_amps(cc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> tuple[Incomplete, Incomplete]: ...
def add_vvvv_(cc: pyscf.cc.ccsd.CCSDBase, Ht2: Incomplete, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
def energy(cc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
def _make_eris_incore(cc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, fao2mo: Incomplete) -> Incomplete: ...
def _make_eris_outcore(cc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, fao2mo: Incomplete) -> Incomplete: ...
def _mem_usage(cc: pyscf.cc.ccsd.CCSDBase) -> Incomplete: ...
def _memory_4d(cc: pyscf.cc.ccsd.CCSDBase, shape: Incomplete, ibz: bool = ...) -> Incomplete: ...

class KsymAdaptedRCCSD(pyscf.pbc.cc.kccsd_rhf.RCCSD):
    eris_outcore: Incomplete
    ktensor_direct: Incomplete
    rmat: pyscf.pbc.lib.kpts.MORotationMatrix | None
    kqrts: pyscf.pbc.lib.kpts.KQuartets
    emp2: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def init_amps(self, eris: Incomplete) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def amplitudes_to_vector(self, t1: _ArrayLike, t2: _ArrayLike) -> _Array: ...
    def vector_to_amplitudes(self, vec: Incomplete) -> tuple[Incomplete, Incomplete]: ...
    def energy(self, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
    def update_amps(self, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> tuple[Incomplete, Incomplete]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def _finalize(self) -> Self: ...
    def run_diis(self, t1: _ArrayLike, t2: _ArrayLike, istep: Incomplete, normt: Incomplete, de: Incomplete, adiis: Incomplete) -> tuple[Incomplete, _Array]: ...
    def dump_chk(self, t1_t2: Incomplete = ..., frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> Self | Any: ...

class _PhysicistsERIs:
    Lpv: Incomplete
    vvvv: Incomplete
    vovv: Incomplete
    voov: Incomplete
    ovov: Incomplete
    oovv: Incomplete
    ooov: Incomplete
    oooo: Incomplete
    dtype: Incomplete
    fock: Incomplete
    nvir: Incomplete
    nmo: Incomplete
    nocc: Incomplete
    mo_coeff: _Array | None
    kpts: Incomplete
    cell: Incomplete
    mo_energy: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell | None = ...) -> None: ...
    def _common_init_(self, cc: pyscf.cc.ccsd.CCSDBase, mo_coeff: _ArrayLike | None = ...) -> None: ...
