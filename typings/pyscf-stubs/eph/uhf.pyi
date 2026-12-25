# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.hessian.uhf
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.eph import rhf as _rhf_rhf_eph
from pyscf.hessian import uhf as _uhf_uhf_hess
from pyscf.hessian import rhf as _rhf_rhf_hess
from pyscf.scf._response_functions import _gen_uhf_response as _gen_uhf_response
from pyscf.data.nist import MP_ME as MP_ME

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_eph = _rhf_rhf_eph
uhf_hess = _uhf_uhf_hess
rhf_hess = _rhf_rhf_hess
CUTOFF_FREQUENCY: Incomplete
KEEP_IMAG_FREQUENCY: Incomplete
def uhf_deriv_generator(mf: pyscf.scf.hf.SCF, mo_coeff: _ArrayLike, mo_occ: _ArrayLike) -> Incomplete: ...
def get_eph(ephobj: Incomplete, mo1: Incomplete, omega: float, vec: Incomplete, mo_rep: Incomplete) -> _Array: ...

class EPH(pyscf.hessian.uhf.Hessian):
    keep_imag_frequency: bool
    cutoff_frequency: float
    def __init__(self, scf_method: Incomplete, cutoff_frequency: Incomplete = ..., keep_imag_frequency: Incomplete = ...) -> None: ...
    def get_mode(self, mol: pyscf.gto.mole.MoleBase | None = ..., de: Incomplete = ...) -> tuple[Incomplete, _Array]: ...
    def get_eph(self, mo1: Incomplete, omega: float, vec: Incomplete, mo_rep: Incomplete) -> _Array: ...
    def vnuc_generator(self, mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
    def kernel(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_rep: bool = ...) -> tuple[Incomplete, Incomplete]: ...
