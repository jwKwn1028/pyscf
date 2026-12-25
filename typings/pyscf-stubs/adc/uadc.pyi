# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.adc.uadc_ea
import pyscf.adc.uadc_ee
import pyscf.adc.uadc_ip
import pyscf.adc.uadc_ip_cvs
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.adc import uadc_ao2mo as uadc_ao2mo
from pyscf.adc import uadc_amplitudes as uadc_amplitudes
from pyscf import df as df
from pyscf import scf as scf
from pyscf.data.nist import HARTREE2EV as HARTREE2EV

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(adc: Incomplete, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
def make_ref_rdm1(adc: Incomplete, with_frozen: bool = ..., ao_repr: bool = ...) -> tuple[_Array, _Array]: ...
def get_ref_spin_square(adc: Incomplete) -> float: ...
def get_frozen_mask(myadc: Incomplete) -> tuple[_Array, _Array]: ...
def _mo_splitter(myadc: Incomplete) -> tuple[list[Any], list[Any]]: ...

class UADC(pyscf.lib.misc.StreamObject):
    incore_complete: bool
    _keys: Incomplete
    dip_mom_nuc: Incomplete
    dip_mom: Incomplete
    compute_spin_square: Incomplete
    X: Incomplete
    E: Incomplete
    U: Incomplete
    P: Incomplete
    eris: Incomplete
    ncvs: Incomplete
    spec_factor_print_tol: Incomplete
    evec_print_tol: Incomplete
    approx_trans_moments: Incomplete
    compute_properties: Incomplete
    with_df: Incomplete
    method_type: str
    method: str
    chkfile: Incomplete
    thresh_naf: float
    if_naf: bool
    naux: int | None
    nvir_a: Incomplete
    nvir_b: Incomplete
    nocc_a: Incomplete
    nocc_b: Incomplete
    _nvir: Incomplete
    scf_energy: Incomplete
    mo_energy_a: Incomplete
    mo_energy_b: Incomplete
    f_ov: Incomplete
    mo_coeff: Incomplete
    _nocc: Incomplete
    _nmo: Incomplete
    frozen: Incomplete
    if_heri_eris: bool
    imds: Incomplete
    t2: Incomplete
    t1: Incomplete
    e_corr: float | None
    mo_coeff_hf: Incomplete
    mo_energy_hf: tuple[Incomplete, Incomplete]
    mo_occ: Incomplete
    tol_residual: Incomplete
    conv_tol: Incomplete
    max_cycle: Incomplete
    max_space: Incomplete
    max_memory: float
    stdout: Incomplete
    _scf: Incomplete
    mol: Incomplete
    gs_spin_square: float
    _adc_es: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ..., f_ov: Incomplete = ...) -> None: ...
    def semi_canonicalize_orbitals(self, f: Incomplete, nocc: int | Sequence[int], C: Incomplete) -> tuple[Incomplete, _Array, Incomplete, Incomplete]: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def dump_flags_gs(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def kernel_gs(self, eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete] | Any: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete] | Any: ...
    def _finalize(self) -> Self: ...
    def ea_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, pyscf.adc.uadc_ea.UADCEA]: ...
    def ee_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, pyscf.adc.uadc_ee.UADCEE]: ...
    def ip_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, pyscf.adc.uadc_ip.UADCIP]: ...
    def ip_cvs_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, pyscf.adc.uadc_ip_cvs.UADCIPCVS]: ...
    def density_fit(self, auxbasis: Incomplete = ..., with_df: Incomplete = ...) -> Self: ...
    def analyze(self) -> None: ...
    def compute_dyson_mo(self) -> Incomplete: ...
    def make_rdm1(self, with_frozen: bool = ..., ao_repr: bool = ...) -> tuple[Incomplete, Incomplete]: ...
    def compute_amplitudes(self, eris: Incomplete) -> tuple[tuple[Incomplete, Incomplete, Incomplete], tuple[tuple[Incomplete, Incomplete, Incomplete], Incomplete], Incomplete]: ...
    def compute_energy(self, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
    def transform_integrals(self) -> Incomplete: ...
    def make_ref_rdm1(self, with_frozen: bool = ..., ao_repr: bool = ...) -> tuple[_Array, _Array]: ...
    def get_ref_spin_square(self) -> float: ...
    def get_frozen_mask(self) -> tuple[_Array, _Array]: ...
    def _mo_splitter(self) -> tuple[list[Any], list[Any]]: ...
