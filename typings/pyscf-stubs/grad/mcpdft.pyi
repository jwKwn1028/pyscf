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

from pyscf.mcscf import newton_casscf as newton_casscf
from pyscf.mcscf import casci as casci
from pyscf.mcscf import mc1step as mc1step
from pyscf.grad import rks as _rks_rks_grad
from pyscf.dft import gen_grid as gen_grid
from pyscf.lib import logger as logger
from pyscf.lib.numpy_helper import pack_tril as pack_tril
from pyscf.lib.misc import current_memory as current_memory
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib.numpy_helper import tag_array as tag_array
from pyscf.grad import sacasscf as sacasscf
from pyscf.mcscf.casci import cas_natorb as cas_natorb
from pyscf.mcpdft.pdft_eff import _contract_eff_rho as _contract_eff_rho
from pyscf.mcpdft.otpd import get_ontop_pair_density as get_ontop_pair_density
from pyscf.mcpdft.otpd import _grid_ao2mo as _grid_ao2mo
from pyscf.mcpdft import _dms as _dms

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
BLKSIZE: Incomplete
def gfock_sym(mc: pyscf.mcscf.casci.CASBase, mo_coeff: _ArrayLike, casdm1: Incomplete, casdm2: Incomplete, h1e: _ArrayLike, eris: Incomplete) -> _Array: ...
def xc_response(ot: Incomplete, vot: Incomplete, rho: _ArrayLike, Pi: Incomplete, weights: _ArrayLike, moval_occ: Incomplete, aoval: Incomplete, mo_occ: _ArrayLike, mo_occup: Incomplete, ncore: int | Sequence[int], nocc: int | Sequence[int], casdm2_pack: Incomplete, ndpi: Incomplete, mo_cas: Incomplete) -> _Array: ...
def pack_casdm2(cascm2: Incomplete, ncas: int) -> Incomplete: ...
def sum_terms(mf_grad: pyscf.grad.rhf.GradientsBase, mol: pyscf.gto.mole.MoleBase, atmlst: Sequence[int] | _Array, dm1: Incomplete, gfock: Incomplete, coul_term: Incomplete, dvxc: Incomplete) -> tuple[_Array, _Array, _Array, Incomplete, _Array]: ...
def mcpdft_HellmanFeynman_grad(mc: pyscf.mcscf.casci.CASBase, ot: Incomplete, veff1: Incomplete, veff2: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., max_memory: float | None = ..., auxbasis_response: bool = ...) -> Incomplete: ...

class Gradients(pyscf.grad.sacasscf.Gradients):
    e_mcscf: Incomplete
    state: Incomplete
    def __init__(self, pdft: Incomplete, state: Incomplete = ...) -> None: ...
    def _not_implemented_check(self) -> None: ...
    def get_wfn_response(self, state: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., mo: Incomplete = ..., ci: Incomplete = ..., veff1: Incomplete = ..., veff2: Incomplete = ..., nlag: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
    def get_ham_response(self, state: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., mo: Incomplete = ..., ci: Incomplete = ..., eris: Incomplete = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., veff1: Incomplete = ..., veff2: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
    def get_init_guess(self, bvec: Incomplete, Adiag: Incomplete, Aop: Incomplete, precond: Incomplete) -> Incomplete: ...
    def kernel(self, **kwargs: Any) -> Incomplete: ...
    def project_Aop(self, Aop: Incomplete, ci: Incomplete, state: Incomplete) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
