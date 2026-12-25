# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.hessian.rhf
import pyscf.hessian.uks

from pyscf import lib as lib
from pyscf.hessian import uks as _uks_uks_hess
from pyscf.hessian import rks as _rks_rks_hess
from pyscf.hessian import rhf as _rhf_rhf_hess
from pyscf.grad import rks as _rks_rks_grad
from pyscf.dft import numint as numint
from pyscf.eph import rhf as _rhf_rhf_eph
from pyscf.eph.uhf import uhf_deriv_generator as uhf_deriv_generator
from pyscf.data.nist import MP_ME as MP_ME

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

uks_hess = _uks_uks_hess
rks_hess = _rks_rks_hess
rhf_hess = _rhf_rhf_hess
rks_grad = _rks_rks_grad
rhf_eph = _rhf_rhf_eph
CUTOFF_FREQUENCY: Incomplete
KEEP_IMAG_FREQUENCY: Incomplete
def _get_vxc_deriv1(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, max_memory: float) -> tuple[_Array, _Array]: ...
def get_eph(ephobj: Incomplete, mo1: Incomplete, omega: float, vec: Incomplete, mo_rep: Incomplete) -> _Array: ...

class EPH(pyscf.hessian.uks.Hessian):
    keep_imag_frequency: bool
    cutoff_frequency: float
    def __init__(self, scf_method: Incomplete, cutoff_frequency: Incomplete = ..., keep_imag_frequency: Incomplete = ...) -> None: ...
    def get_mode(self, mol: pyscf.gto.mole.MoleBase | None = ..., de: Incomplete = ...) -> tuple[Incomplete, _Array]: ...
    def get_eph(self, mo1: Incomplete, omega: float, vec: Incomplete, mo_rep: Incomplete) -> _Array: ...
    def vnuc_generator(self, mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
    def kernel(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_rep: bool = ...) -> tuple[Incomplete, Incomplete]: ...
