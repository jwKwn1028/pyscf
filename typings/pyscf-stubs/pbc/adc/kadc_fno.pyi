# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.pbc.adc.kadc_rhf
import pyscf.pbc.lib.kpts_helper
import pyscf.scf.hf

from pyscf import ao2mo as ao2mo
from pyscf.adc import radc_ao2mo as radc_ao2mo
from pyscf import lib as lib
from pyscf.pbc import scf as scf
from pyscf.pbc import df as df
from pyscf.pbc import mp as mp
from pyscf.lib import logger as logger
from pyscf.pbc.adc import kadc_rhf as kadc_rhf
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
from pyscf.pbc import tools as tools

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _count_thresholds(thresh: Incomplete, pct_occ: Incomplete, nvir_act: Incomplete) -> Incomplete: ...
def _pick(param: Incomplete, i: Incomplete) -> Incomplete: ...

class RADC2FNO(pyscf.pbc.adc.kadc_rhf.RADC):
    _keys: Incomplete
    e_corr_fno: float | Sequence[float] | None
    if_ref_qp: Incomplete
    ref_state: Incomplete
    mode: str
    rdm1_ss: Incomplete
    e_corr_can: Incomplete
    p_can: Incomplete
    v_can: Incomplete
    e_can: Incomplete
    is_qp: float
    delta_e_qp: Incomplete
    delta_e_corr: Incomplete
    delta_e: Incomplete
    _adc_es: Incomplete
    t2: Incomplete
    t1: Incomplete
    mo_occ: list[Any]
    frozen: Incomplete
    mo_energy: Incomplete
    mo_coeff: Incomplete
    p_ssfno: Incomplete
    v_ssfno: Incomplete
    e_ssfno: Incomplete
    spec_factor_print_tol: float
    evec_print_tol: float
    method_type: str
    tol_residual: float
    conv_tol: float
    _scf: pyscf.scf.hf.SCF
    mol: pyscf.gto.mole.MoleBase
    khelper: pyscf.pbc.lib.kpts_helper.KptsHelper
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def _reset_adc_state(self) -> None: ...
    def kernel_gs(self, eris: Incomplete = ..., thresh: Incomplete = ..., pct_occ: Incomplete = ..., nvir_act: Incomplete = ...) -> None: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., thresh: Incomplete = ..., pct_occ: Incomplete = ..., nvir_act: Incomplete = ..., kptlist: Incomplete = ...) -> None: ...
    def compute_correction(self, kptlist: Incomplete = ..., nroots: int | None = ..., guess: Incomplete = ..., if_gs: bool = ...) -> None: ...
    def correct(self, e: Incomplete, i: Incomplete = ...) -> Incomplete: ...
    def correct_corr(self, e: Incomplete, i: Incomplete = ...) -> Incomplete: ...
    def make_ss_rdm1(self, log: pyscf.lib.logger.Logger, cput0: Incomplete, kptlist: Incomplete = ..., nroots: int | None = ..., guess: Incomplete = ..., if_gs: bool = ...) -> None: ...
    def make_fno(self, rdm1_ss: Incomplete, mf: pyscf.scf.hf.SCF, log: pyscf.lib.logger.Logger, thresh: Incomplete = ..., pct_occ: Incomplete = ..., nvir_act: Incomplete = ...) -> None: ...
