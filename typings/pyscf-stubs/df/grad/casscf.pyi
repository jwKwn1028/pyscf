# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.casci
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc

from pyscf import gto as gto
from pyscf import lib as lib
from pyscf import ao2mo as ao2mo
from pyscf.lib import logger as logger
from pyscf.grad import casci as _casci_casci_grad
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad.mp2 import _shell_prange as _shell_prange
from pyscf.df.grad import rhf as _rhf_dfrhf_grad
from pyscf.df.grad.casdm2_util import solve_df_rdm2 as solve_df_rdm2
from pyscf.df.grad.casdm2_util import grad_elec_dferi as grad_elec_dferi
from pyscf.df.grad.casdm2_util import grad_elec_auxresponse_dferi as grad_elec_auxresponse_dferi
from pyscf.mcscf.addons import StateAverageMCSCFSolver as StateAverageMCSCFSolver

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

casci_grad = _casci_casci_grad
rhf_grad = _rhf_rhf_grad
dfrhf_grad = _rhf_dfrhf_grad
def grad_elec(mc_grad: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., eris: Incomplete = ...) -> Incomplete: ...
def as_scanner(mcscf_grad: Incomplete) -> Incomplete: ...

class CASSCF_GradScanner(pyscf.lib.misc.GradScanner):
    mol: Incomplete
    def __init__(self, g: Incomplete) -> None: ...
    def __call__(self, mol_or_geom: Incomplete, **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...

class Gradients(pyscf.grad.casci.Gradients):
    auxbasis_response: Incomplete
    with_df: Incomplete
    de: Incomplete
    atmlst: Incomplete
    def __init__(self, mc: Incomplete) -> None: ...
    def get_jk(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ...) -> tuple[Incomplete, Incomplete]: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., eris: Incomplete = ...) -> Incomplete: ...
    def _finalize(self) -> None: ...
    def grad_elec(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., eris: Incomplete = ...) -> Incomplete: ...
    def as_scanner(self) -> Incomplete: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
