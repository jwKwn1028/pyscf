# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.adc.radc
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.pbc.adc.kadc_rhf_ea
import pyscf.pbc.adc.kadc_rhf_ip
import pyscf.scf.hf

from pyscf import ao2mo as ao2mo
from pyscf.adc import radc_ao2mo as radc_ao2mo
from pyscf import lib as lib
from pyscf.pbc import scf as scf
from pyscf.pbc import df as df
from pyscf.pbc import mp as mp
from pyscf.lib import logger as logger
from pyscf.pbc.adc import kadc_rhf_amplitudes as kadc_rhf_amplitudes
from pyscf.pbc.adc import kadc_ao2mo as kadc_ao2mo
from pyscf.pbc.adc import dfadc as dfadc
from pyscf.pbc.mp.kmp2 import get_nocc as get_nocc
from pyscf.pbc.mp.kmp2 import get_nmo as get_nmo
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx
from pyscf.pbc.mp.kmp2 import _padding_k_idx as _padding_k_idx
from pyscf.pbc.mp.kmp2 import padded_mo_coeff as padded_mo_coeff
from pyscf.pbc.mp.kmp2 import get_frozen_mask as get_frozen_mask
from pyscf.pbc.mp.kmp2 import _add_padding as _add_padding
from pyscf.pbc.cc.kccsd_rhf import _get_epq as _get_epq
from pyscf.pbc.cc.kccsd_t_rhf import _get_epqr as _get_epqr
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.lib.parameters import LOOSE_ZERO_TOL as LOOSE_ZERO_TOL
from pyscf.lib.parameters import LARGE_DENOM as LARGE_DENOM
from pyscf.data.nist import HARTREE2EV as HARTREE2EV
from pyscf.pbc.scf.hf import INVALID_ORBITAL_ENERGY as INVALID_ORBITAL_ENERGY

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(adc: Incomplete, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., kptlist: Incomplete = ...) -> tuple[_Array, _Array, _Array, _Array]: ...
def make_ref_rdm1(adc: Incomplete, with_frozen: bool = ..., ao_repr: bool = ...) -> _Array: ...
def mo_splitter(myadc: Incomplete) -> list[Any]: ...
def orbital_number_lists(myadc: Incomplete) -> tuple[_Array, _Array, _Array, _Array, _Array]: ...

class RADC(pyscf.adc.radc.RADC):
    _keys: Incomplete
    eris: Incomplete
    if_corr: Incomplete
    U: Incomplete
    keep_exxdiv: Incomplete
    imds: Incomplete
    chnk_size: Incomplete
    t2: Incomplete
    t1: Incomplete
    kop_npick: Incomplete
    nkop_chk: Incomplete
    _nvir: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    approx_trans_moments: Incomplete
    compute_properties: Incomplete
    frozen: Incomplete
    mo_energy: Incomplete
    mo_occ: Incomplete
    mo_coeff: Incomplete
    cell: Incomplete
    khelper: Incomplete
    scf_energy: Incomplete
    tol_residual: Incomplete
    conv_tol: Incomplete
    max_cycle: Incomplete
    max_space: Incomplete
    method_type: Incomplete
    exxdiv: Incomplete
    kpts: Incomplete
    _scf: Incomplete
    with_df: Incomplete
    _adc_es: Incomplete
    spec_factor_print_tol: float
    evec_print_tol: float
    mol: pyscf.gto.mole.MoleBase
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ...) -> None: ...
    @property
    def nkpts(self) -> int: ...
    @property
    def nocc(self) -> Incomplete: ...
    @property
    def nmo(self) -> Incomplete: ...
    def kernel_gs(self, eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete] | Any: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., kptlist: Incomplete = ...) -> tuple[_Array, _Array, _Array, _Array] | Any: ...
    def _close_amp_scratch(self) -> None: ...
    def ip_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., kptlist: Incomplete = ...) -> tuple[_Array, _Array, _Array, _Array, pyscf.pbc.adc.kadc_rhf_ip.RADCIP]: ...
    def ea_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., kptlist: Incomplete = ...) -> tuple[_Array, _Array, _Array, _Array, pyscf.pbc.adc.kadc_rhf_ea.RADCEA]: ...
    def density_fit(self, auxbasis: Incomplete = ..., with_df: Incomplete = ...) -> Self: ...
    def make_rdm1(self, kptlist: Incomplete, root: Incomplete = ..., K_idx: Incomplete = ..., with_frozen: bool = ..., ao_repr: bool = ..., if_ss: bool = ...) -> Incomplete: ...
    def make_ref_rdm1(self, with_frozen: bool = ..., ao_repr: bool = ...) -> _Array: ...
    def transform_integrals(self) -> Incomplete: ...
    def compute_amplitudes(self, eris: Incomplete) -> tuple[tuple[Incomplete, None], tuple[Incomplete, Incomplete], Incomplete]: ...
    def compute_energy(self, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
    def compute_amplitudes_energy(self, eris: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ..., if_corr: bool = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_chnk_size(self) -> int: ...
    def get_nocc(self, per_kpoint: bool = ...) -> Incomplete: ...
    def get_nmo(self, per_kpoint: bool = ...) -> Incomplete: ...
