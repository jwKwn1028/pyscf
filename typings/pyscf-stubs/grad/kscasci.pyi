# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.casci
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.mcscf.casci

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.scf import hf as hf
from pyscf.scf import rohf as rohf
from pyscf.grad import casci as _casci_casci_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

casci_grad = _casci_casci_grad
def _check_supported_orbital_source(mc: pyscf.mcscf.casci.CASBase) -> None: ...
def grad_elec(mc_grad: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...

class Gradients(pyscf.grad.casci.Gradients):
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def grad_elec(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
