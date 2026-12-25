# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.rhf
import pyscf.grad.sacasscf
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.mcscf.casci
import pyscf.mcscf.mc1step

from pyscf.grad import rks as _rks_rks_grad
from pyscf.dft import gen_grid as gen_grid
from pyscf.lib import logger as logger
from pyscf.lib.numpy_helper import tag_array as tag_array
from pyscf.lib.numpy_helper import pack_tril as pack_tril
from pyscf.lib.misc import current_memory as current_memory
from pyscf.mcscf import casci as casci
from pyscf.mcscf import mc1step as mc1step
from pyscf.mcscf import newton_casscf as newton_casscf
from pyscf.grad import sacasscf as sacasscf
from pyscf.mcscf.casci import cas_natorb as cas_natorb
from pyscf.mcpdft.otpd import get_ontop_pair_density as get_ontop_pair_density
from pyscf.mcpdft.otpd import _grid_ao2mo as _grid_ao2mo
from pyscf.mcpdft.tfnal_derivs import contract_fot as contract_fot
from pyscf.mcpdft.tfnal_derivs import unpack_vot as unpack_vot
from pyscf.mcpdft.tfnal_derivs import contract_vot as contract_vot
from pyscf.mcpdft import _dms as _dms
from pyscf.mcpdft import mspdft as mspdft
from pyscf.grad import mcpdft as _mcpdft_mcpdft_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
mcpdft_grad = _mcpdft_mcpdft_grad
BLKSIZE: Incomplete
def get_ontop_response(mc: pyscf.mcscf.casci.CASBase, ot: Incomplete, state: Incomplete, atmlst: Sequence[int] | _Array, casdm1: Incomplete, casdm1_0: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., max_memory: float | None = ...) -> tuple[_Array, _Array, _Array]: ...
def lpdft_HellmanFeynman_grad(mc: pyscf.mcscf.casci.CASBase, ot: Incomplete, state: Incomplete, feff1: Incomplete, feff2: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., max_memory: float | None = ..., auxbasis_response: bool = ...) -> Incomplete: ...

class Gradients(pyscf.grad.sacasscf.Gradients):
    e_mcscf: Incomplete
    state: Incomplete
    eris: Incomplete
    def __init__(self, pdft: Incomplete, state: Incomplete = ...) -> None: ...
    def _not_implemented_check(self) -> None: ...
    def kernel(self, **kwargs: Any) -> Incomplete: ...
    def get_wfn_response(self, state: int | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., mo: _ArrayLike | None = ..., ci: Incomplete = ..., feff1: _ArrayLike | None = ..., feff2: Incomplete = ..., **kwargs: Any) -> _Array: ...
    def get_ham_response(self, state: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., mo: Incomplete = ..., ci: Incomplete = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., feff1: Incomplete = ..., feff2: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
    def get_otp_gradient_response(self, mo: _ArrayLike | None = ..., ci: Incomplete = ..., state: int = ...) -> Incomplete: ...
    def get_Aop_Adiag(self, verbose: int | pyscf.lib.logger.Logger | None = ..., mo: Incomplete = ..., ci: Incomplete = ..., eris: Incomplete = ..., state: Incomplete = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...
    def pack_uniq_var(self, xorb: Incomplete, xci: Incomplete) -> _Array: ...
    def unpack_uniq_var(self, x: Incomplete) -> tuple[Incomplete, list[Any]]: ...
    def make_fcasscf(self, state: int | None = ..., casscf_attr: Incomplete = ..., fcisolver_attr: Incomplete = ...) -> pyscf.mcscf.mc1step.CASSCF: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
