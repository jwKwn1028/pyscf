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
import pyscf.lib.misc
import pyscf.mcscf.mc1step

from pyscf import gto as gto
from pyscf import mcscf as mcscf
from pyscf import lib as lib
from pyscf import ao2mo as ao2mo
from pyscf.grad import lagrange as lagrange
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad import sacasscf as _sacasscf_sacasscf_grad
from pyscf.grad import casscf as _casscf_casscf_grad
from pyscf.grad.mp2 import _shell_prange as _shell_prange
from pyscf.mcscf import mc1step as mc1step
from pyscf.mcscf import mc1step_symm as mc1step_symm
from pyscf.mcscf import newton_casscf as newton_casscf
from pyscf.mcscf.addons import StateAverageMCSCFSolver as StateAverageMCSCFSolver
from pyscf.df.grad import casscf as _casscf_dfcasscf_grad
from pyscf.df.grad import rhf as _rhf_dfrhf_grad
from pyscf.fci.addons import _unpack_nelec as _unpack_nelec
from pyscf.fci.spin_op import spin_square0 as spin_square0
from pyscf.fci import cistring as cistring
from pyscf.df.grad.casdm2_util import solve_df_rdm2 as solve_df_rdm2
from pyscf.df.grad.casdm2_util import grad_elec_dferi as grad_elec_dferi
from pyscf.df.grad.casdm2_util import grad_elec_auxresponse_dferi as grad_elec_auxresponse_dferi

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
sacasscf_grad = _sacasscf_sacasscf_grad
casscf_grad = _casscf_casscf_grad
dfcasscf_grad = _casscf_dfcasscf_grad
dfrhf_grad = _rhf_dfrhf_grad
def Lorb_dot_dgorb_dx(Lorb: Incomplete, mc: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., eris: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., auxbasis_response: bool = ...) -> _Array: ...
def Lci_dot_dgci_dx(Lci: Incomplete, weights: _ArrayLike, mc: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., eris: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., auxbasis_response: bool = ...) -> _Array: ...
def as_scanner(mcscf_grad: Incomplete, state: Incomplete = ...) -> Incomplete: ...

class CASSCF_GradScanner(pyscf.lib.misc.GradScanner):
    state: Incomplete
    mol: Incomplete
    e_mcscf: Incomplete
    def __init__(self, g: Incomplete, state: Incomplete) -> None: ...
    def __call__(self, mol_or_geom: Incomplete, **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...

class Gradients(pyscf.grad.sacasscf.Gradients):
    auxbasis_response: Incomplete
    def __init__(self, mc: Incomplete, state: Incomplete = ...) -> None: ...
    def kernel(self, **kwargs: Any) -> Incomplete: ...
    def get_LdotJnuc(self, Lvec: Incomplete, **kwargs: Any) -> Incomplete: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
    def pack_uniq_var(self, xorb: Incomplete, xci: Incomplete) -> _Array: ...
    def unpack_uniq_var(self, x: Incomplete) -> tuple[Incomplete, list[Any]]: ...
    def make_fcasscf(self, state: int | None = ..., casscf_attr: Incomplete = ..., fcisolver_attr: Incomplete = ...) -> pyscf.mcscf.mc1step.CASSCF: ...
    def get_wfn_response(self, atmlst: Sequence[int] | _Array | None = ..., state: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., mo: Incomplete = ..., ci: Incomplete = ..., eris: Incomplete = ..., **kwargs: Any) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
