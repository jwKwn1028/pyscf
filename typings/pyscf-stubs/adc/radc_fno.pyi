# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.adc.radc
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf.adc import radc as radc

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike


class RADC2FNO(pyscf.adc.radc.RADC):
    _keys: Incomplete
    trans_guess: bool
    if_ref_qp: bool
    ref_state: int | None
    rdm1_ss: _Array | None
    e_corr_can: float | None
    p_ssfno: _Array | None
    p_can: _Array | None
    v_can: _Array | None
    e_can: Sequence[float] | None
    is_qp: float
    delta_e_qp: float | None
    delta_e_corr: float | None
    delta_e: Sequence[float] | None
    eris: Incomplete
    e_ssfno: Incomplete
    v_ssfno: Incomplete
    mo_coeff: Incomplete
    mo_energy: Incomplete
    frozen: Incomplete
    _nmo: Incomplete
    spec_factor_print_tol: float
    evec_print_tol: float
    method_type: str
    tol_residual: float
    conv_tol: float
    _scf: pyscf.scf.hf.SCF
    mol: pyscf.gto.mole.MoleBase
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ...) -> None: ...
    def kernel_gs(self, eris: Incomplete = ..., thresh: Incomplete = ..., pct_occ: Incomplete = ..., nvir_act: Incomplete = ...) -> None: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., thresh: Incomplete = ..., pct_occ: Incomplete = ..., nvir_act: Incomplete = ...) -> None: ...
    def compute_correction(self, mf: pyscf.scf.hf.SCF, nroots: int | None = ..., eris: Incomplete = ..., guess: Incomplete = ..., if_gs: bool = ...) -> None: ...
    def correct(self, e: Incomplete) -> Incomplete: ...
    def correct_corr(self, e: Incomplete) -> Incomplete: ...
    def make_ss_rdm1(self, nroots: int, guess: Incomplete, if_gs: bool = ...) -> None: ...
    def make_fno(self, rdm1_ss: Incomplete, mf: pyscf.scf.hf.SCF, thresh: Incomplete, pct_occ: Incomplete, nvir_act: Incomplete) -> None: ...
