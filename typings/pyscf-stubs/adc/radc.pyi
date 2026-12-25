# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.adc.radc_ee
import pyscf.adc.radc_ip_cvs
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.adc import radc_ao2mo as radc_ao2mo
from pyscf.adc import radc_amplitudes as radc_amplitudes
from pyscf import df as df
from pyscf.mp import mp2 as mp2
from pyscf.data.nist import HARTREE2EV as HARTREE2EV

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(adc: Incomplete, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
def make_ref_rdm1(adc: Incomplete, with_frozen: bool = ..., ao_repr: bool = ...) -> _Array: ...
def get_frozen_mask(adc: Incomplete) -> _Array: ...

class RADC(pyscf.lib.misc.StreamObject):
    incore_complete: bool
    async_io: Incomplete
    blkmin: Incomplete
    memorymin: Incomplete
    _keys: Incomplete
    dip_mom_nuc: _Array
    dip_mom: Incomplete
    X: Incomplete
    P: Incomplete
    U: Incomplete
    E: Incomplete
    eris: Incomplete
    ncvs: Incomplete
    spec_factor_print_tol: Incomplete
    evec_print_tol: Incomplete
    approx_trans_moments: Incomplete
    compute_properties: Incomplete
    with_df: Incomplete
    method_type: Incomplete
    method: str
    chkfile: Incomplete
    _nvir: Incomplete
    scf_energy: Incomplete
    mo_energy: Incomplete
    mo_coeff: Incomplete
    _nocc: Incomplete
    _nmo: Incomplete
    if_heri_eris: bool
    thresh_naf: float
    if_naf: bool
    naux: int | None
    mo_coeff_hf: Incomplete
    imds: Incomplete
    t2: Incomplete
    t1: Incomplete
    e_corr: float | None
    mo_occ: Incomplete
    frozen: Incomplete
    tol_residual: Incomplete
    conv_tol: Incomplete
    max_cycle: Incomplete
    max_space: Incomplete
    max_memory: float
    stdout: Incomplete
    _scf: Incomplete
    mol: Incomplete
    _adc_es: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def dump_flags_gs(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def kernel_gs(self, eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete] | Any: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete] | Any: ...
    def _finalize(self) -> Self: ...
    def ea_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, RADC]: ...
    def ee_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, pyscf.adc.radc_ee.RADCEE]: ...
    def ip_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, RADC]: ...
    def ip_cvs_adc(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, pyscf.adc.radc_ip_cvs.RADCIPCVS]: ...
    def density_fit(self, auxbasis: Incomplete = ..., with_df: Incomplete = ...) -> Self: ...
    def analyze(self) -> None: ...
    def compute_dyson_mo(self) -> Incomplete: ...
    def make_rdm1(self, with_frozen: bool = ..., ao_repr: bool = ...) -> Incomplete: ...
    def compute_amplitudes(self, eris: Incomplete) -> tuple[tuple[Incomplete, Incomplete], tuple[Incomplete, Incomplete], Incomplete]: ...
    def compute_energy(self, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
    def transform_integrals(self) -> Incomplete: ...
    def make_ref_rdm1(self, with_frozen: bool = ..., ao_repr: bool = ...) -> _Array: ...
    def get_frozen_mask(self) -> _Array: ...
