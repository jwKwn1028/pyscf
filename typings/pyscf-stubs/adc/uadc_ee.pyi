# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.adc.uadc
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf import symm as symm
from pyscf.lib import logger as logger
from pyscf.adc import uadc as uadc
from pyscf.scf import hf_symm as hf_symm
from pyscf.adc import uadc_ao2mo as uadc_ao2mo
from pyscf.adc import uadc_amplitudes as uadc_amplitudes
from pyscf.adc import radc_ao2mo as radc_ao2mo
from pyscf.adc import dfadc as dfadc
from pyscf import scf as scf
from pyscf.data.nist import HARTREE2EV as HARTREE2EV

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_imds(adc: Incomplete, eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def get_diag(adc: Incomplete, M_ia_jb: Incomplete = ..., eris: Incomplete = ...) -> _Array: ...
def matvec(adc: Incomplete, M_ia_jb: Incomplete = ..., eris: Incomplete = ...) -> Incomplete: ...
def make_rdm1(adc: Incomplete) -> tuple[list[Any], list[Any]]: ...
def make_rdm1_eigenvectors(adc: Incomplete, L: Incomplete, R: Incomplete) -> tuple[_Array, _Array]: ...
def make_rdm1_symm_eigenvectors(adc: Incomplete, L: Incomplete, R: Incomplete) -> tuple[_Array, _Array]: ...
def get_spin_square(adc: Incomplete) -> tuple[_Array, tuple[_Array, _Array]]: ...
def get_trans_moments(adc: Incomplete) -> tuple[_Array, _Array]: ...
def analyze_eigenvector(adc: Incomplete) -> None: ...
def analyze_spec_factor(adc: Incomplete) -> None: ...
def get_properties(adc: Incomplete, nroots: int = ...) -> tuple[Incomplete, Incomplete]: ...
def analyze(myadc: Incomplete) -> None: ...

class UADCEE(pyscf.adc.uadc.UADC):
    _keys: set[Any]
    dip_mom_nuc: Incomplete
    dip_mom: Incomplete
    compute_spin_square: Incomplete
    mo_occ: Incomplete
    frozen: Incomplete
    f_ov: Incomplete
    _adc_es: UADCEE
    X: Incomplete
    P: Incomplete
    U: Incomplete
    E: Incomplete
    evec_print_tol: Incomplete
    spec_factor_print_tol: Incomplete
    approx_trans_moments: Incomplete
    compute_properties: Incomplete
    with_df: Incomplete
    ncvs: Incomplete
    nmo_b: Incomplete
    nmo_a: Incomplete
    mo_energy_b: Incomplete
    mo_energy_a: Incomplete
    mo_coeff_hf: Incomplete
    mo_coeff: Incomplete
    nvir_b: Incomplete
    nvir_a: Incomplete
    nocc_b: Incomplete
    nocc_a: Incomplete
    _nvir: Incomplete
    _nocc: Incomplete
    _scf: Incomplete
    imds: Incomplete
    t2: Incomplete
    t1: Incomplete
    tol_residual: Incomplete
    conv_tol: float
    max_cycle: int
    max_space: int
    stdout: Incomplete
    mol: Incomplete
    def __init__(self, adc: Incomplete) -> None: ...
    def get_init_guess(self, nroots: int = ..., diag: _ArrayLike | None = ..., ascending: bool = ..., type: Incomplete = ..., eris: Incomplete = ..., ini: Incomplete = ...) -> Incomplete: ...
    def gen_matvec(self, imds: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, _Array]: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
    def get_imds(self, eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_diag(self, M_ia_jb: Incomplete = ..., eris: Incomplete = ...) -> _Array: ...
    def matvec(self, M_ia_jb: Incomplete = ..., eris: Incomplete = ...) -> Incomplete: ...
    def get_trans_moments(self) -> tuple[_Array, _Array]: ...
    def get_spin_square(self) -> tuple[_Array, tuple[_Array, _Array]]: ...
    def _make_rdm1(self) -> tuple[list[Any], list[Any]]: ...
    def get_properties(self, nroots: int = ...) -> tuple[Incomplete, Incomplete]: ...
    def analyze_eigenvector(self) -> None: ...
    def analyze_spec_factor(self) -> None: ...
    def analyze(self) -> None: ...
