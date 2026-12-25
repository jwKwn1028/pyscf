# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.adc.uadc
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.adc import uadc_ao2mo as uadc_ao2mo
from pyscf.adc import uadc_amplitudes as uadc_amplitudes
from pyscf.adc import uadc as uadc
from pyscf import df as df
from pyscf import scf as scf
from pyscf.data.nist import HARTREE2EV as HARTREE2EV

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike


class UADC2FNO(pyscf.adc.uadc.UADC):
    _keys: Incomplete
    if_osfno: bool
    trans_guess: Incomplete
    if_ref_qp: Incomplete
    ref_state: Incomplete
    rdm1_ss: Incomplete
    e_corr_can: Incomplete
    p_ssfno: Incomplete
    p_can: Incomplete
    v_can: Incomplete
    e_can: Incomplete
    is_qp: float
    delta_e_qp: Incomplete
    delta_e_corr: Incomplete
    delta_e: Incomplete
    eris: Incomplete
    e_ssfno: Incomplete
    v_ssfno: Incomplete
    mo_coeff: Incomplete
    mo_energy: Incomplete
    frozen: Incomplete
    f_ov: Incomplete
    dip_mom_nuc: _Array
    dip_mom: list[Any]
    X: tuple[None]
    spec_factor_print_tol: float
    evec_print_tol: float
    _nvir: tuple[Incomplete, Incomplete]
    tol_residual: float
    conv_tol: float
    _scf: pyscf.scf.hf.SCF
    mol: pyscf.gto.mole.MoleBase
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ..., f_ov: Incomplete = ...) -> None: ...
    def kernel_gs(self, eris: Incomplete = ..., thresh: Incomplete = ..., pct_occ: Incomplete = ..., nvir_act: Incomplete = ...) -> None: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., thresh: Incomplete = ..., pct_occ: Incomplete = ..., nvir_act: Incomplete = ...) -> None: ...
    def compute_correction(self, mf: pyscf.scf.hf.SCF, nroots: int | None = ..., eris: Incomplete = ..., guess: Incomplete = ..., if_gs: bool = ...) -> None: ...
    def correct(self, e: Incomplete) -> Incomplete: ...
    def correct_corr(self, e: Incomplete) -> Incomplete: ...
    def make_ss_rdm1(self, nroots: int | None = ..., guess: Incomplete = ..., if_gs: bool = ...) -> None: ...
    def make_fno(self, rdm1_ss: Incomplete, thresh: Incomplete, pct_occ: Incomplete, nvir_act: Incomplete) -> None: ...
