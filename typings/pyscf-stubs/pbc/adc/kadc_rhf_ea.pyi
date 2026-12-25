# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.pbc.adc.kadc_rhf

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
from pyscf.pbc import tools as tools

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def vector_size(adc: Incomplete) -> Incomplete: ...
def get_imds(adc: Incomplete, eris: Incomplete = ...) -> _Array: ...
def get_diag(adc: Incomplete, kshift: int, M_ab: Incomplete = ..., eris: Incomplete = ...) -> _Array: ...
def matvec(adc: Incomplete, kshift: int, M_ab: Incomplete = ..., eris: Incomplete = ...) -> Incomplete: ...
def get_trans_moments(adc: Incomplete, kshift: int) -> Incomplete: ...
def get_trans_moments_orbital(adc: Incomplete, orb: Incomplete, kshift: int) -> _Array: ...
def renormalize_eigenvectors(adc: Incomplete, kshift: int, U: Incomplete, nroots: int = ...) -> Incomplete: ...
def make_rdm1(adc: Incomplete, root: Incomplete = ..., kptlist: Incomplete = ..., K_idx: Incomplete = ..., if_ss: bool = ...) -> list[Any]: ...
def make_rdm1_eigenvectors(adc: Incomplete, L: Incomplete, R: Incomplete, kshift: int) -> _Array: ...
def make_rdm1_symm_eigenvectors(adc: Incomplete, L: Incomplete, R: Incomplete, kshift: int, if_ss: Incomplete) -> _Array: ...
def get_properties(adc: Incomplete, kshift: int, U: Incomplete, nroots: int = ...) -> tuple[_Array, Incomplete]: ...
def mask_frozen_ea(adc: Incomplete, v1: Incomplete, v2: Incomplete, kshift: int, const: Incomplete = ...) -> tuple[_Array, _Array]: ...
def ea_contract_r_vvvv(adc: Incomplete, r2: _ArrayLike, vvvv: Incomplete, ka: Incomplete, kb: Incomplete, kc: Incomplete) -> _Array: ...

class RADCEA(pyscf.pbc.adc.kadc_rhf.RADC):
    _keys: set[Any]
    U: Incomplete
    chnk_size: Incomplete
    imds: Incomplete
    mo_energy: Incomplete
    t2: Incomplete
    kop_npick: Incomplete
    nkop_chk: Incomplete
    _nvir: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    frozen: Incomplete
    mo_occ: Incomplete
    mo_coeff: Incomplete
    cell: Incomplete
    khelper: Incomplete
    exxdiv: Incomplete
    kpts: Incomplete
    approx_trans_moments: Incomplete
    compute_properties: Incomplete
    _scf: Incomplete
    method_type: Incomplete
    t1: Incomplete
    tol_residual: Incomplete
    conv_tol: float
    max_cycle: int
    max_space: int
    stdout: Incomplete
    spec_factor_print_tol: float
    evec_print_tol: float
    mol: pyscf.gto.mole.MoleBase
    def __init__(self, adc: Incomplete) -> None: ...
    def get_init_guess(self, nroots: int = ..., diag: _ArrayLike | None = ..., ascending: bool = ..., type: Incomplete = ..., ini: Incomplete = ..., kshift: int | None = ...) -> Incomplete: ...
    def gen_matvec(self, kshift: int, imds: Incomplete = ..., eris: Incomplete = ...) -> tuple[Incomplete, _Array]: ...
    def kernel(self, nroots: int = ..., guess: Incomplete = ..., eris: Incomplete = ..., kptlist: Incomplete = ...) -> tuple[_Array, _Array, _Array, _Array]: ...
    def get_imds(self, eris: Incomplete = ...) -> _Array: ...
    def get_diag(self, kshift: int, M_ab: Incomplete = ..., eris: Incomplete = ...) -> _Array: ...
    def matvec(self, kshift: int, M_ab: Incomplete = ..., eris: Incomplete = ...) -> Incomplete: ...
    def vector_size(self) -> Incomplete: ...
    def get_trans_moments(self, kshift: int) -> Incomplete: ...
    def renormalize_eigenvectors(self, kshift: int, U: Incomplete, nroots: int = ...) -> Incomplete: ...
    def get_properties(self, kshift: int, U: Incomplete, nroots: int = ...) -> tuple[_Array, Incomplete]: ...
    def make_rdm1(self, root: Incomplete = ..., kptlist: Incomplete = ..., K_idx: Incomplete = ..., if_ss: bool = ...) -> list[Any]: ...
