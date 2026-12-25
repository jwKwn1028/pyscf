# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.cisd
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf.ci import ucisd as ucisd
from pyscf.grad import cisd as _cisd_cisd_grad
from pyscf.grad import uccsd as _uccsd_uccsd_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

cisd_grad = _cisd_cisd_grad
uccsd_grad = _uccsd_uccsd_grad
def grad_elec(cigrad: Incomplete, civec: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...

class Gradients(pyscf.grad.cisd.Gradients):
    def grad_elec(self, civec: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
