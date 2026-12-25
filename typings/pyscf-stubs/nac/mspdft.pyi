# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.mspdft
import pyscf.grad.rhf
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.mcscf.mc1step

from pyscf import mcpdft as mcpdft
from pyscf.grad import mspdft as _mspdft_mspdft_grad
from pyscf import lib as lib
from pyscf.fci import direct_spin1 as direct_spin1
from pyscf.nac import sacasscf as _sacasscf_sacasscf_nacs
from pyscf.grad.mspdft import _unpack_state as _unpack_state
from pyscf.nac.sacasscf import _nac_csf as _nac_csf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

mspdft_grad = _mspdft_mspdft_grad
sacasscf_nacs = _sacasscf_sacasscf_nacs
def nac_model(mc_grad: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., si_bra: Incomplete = ..., si_ket: Incomplete = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., atmlst: Sequence[int] | _Array | None = ...) -> _Array: ...

class NonAdiabaticCouplings(pyscf.grad.mspdft.Gradients):
    state: Incomplete
    use_etfs: bool
    mult_ediff: bool
    def __init__(self, mc: Incomplete, state: Incomplete = ..., mult_ediff: bool = ..., use_etfs: bool = ...) -> None: ...
    def get_wfn_response(self, si_bra: Incomplete = ..., si_ket: Incomplete = ..., state: Incomplete = ..., si: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., **kwargs: Any) -> Incomplete: ...
    def get_ham_response(self, **kwargs: Any) -> Incomplete: ...
    def nac_model(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., si: Incomplete = ..., si_bra: Incomplete = ..., si_ket: Incomplete = ..., state: Incomplete = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., atmlst: Sequence[int] | _Array | None = ..., **kwargs: Any) -> Incomplete: ...
    def kernel(self, *args: Any, **kwargs: Any) -> Incomplete: ...
    def make_fcasscf(self, state: int | None = ..., casscf_attr: Incomplete = ..., fcisolver_attr: Incomplete = ...) -> pyscf.mcscf.mc1step.CASSCF: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
