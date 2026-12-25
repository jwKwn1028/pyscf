# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.mp2
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.scf import ucphf as ucphf
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.mp import ump2 as ump2
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad import mp2 as _mp2_mp2_grad
from pyscf.grad.mp2 import has_frozen_orbitals as has_frozen_orbitals

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
mp2_grad = _mp2_mp2_grad
def grad_elec(mp_grad: Incomplete, t2: _ArrayLike, atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
def _response_dm1(mp: Incomplete, Xvo: Incomplete) -> tuple[_Array, _Array]: ...

class Gradients(pyscf.grad.mp2.Gradients):
    def make_rdm1_relaxed(self, ao_repr: bool = ...) -> Incomplete: ...
    def grad_elec(self, t2: _ArrayLike, atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
