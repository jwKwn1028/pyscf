# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.grad.uccsd
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.cc import uccsd_t_rdm as uccsd_t_rdm
from pyscf.cc import uccsd_t_lambda as uccsd_t_lambda
from pyscf.grad import uccsd as _uccsd_uccsd_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

uccsd_grad = _uccsd_uccsd_grad
def grad_elec(cc_grad: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
def _solve_t_lambda(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, t1: _ArrayLike, t2: _ArrayLike, verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete]: ...

class Gradients(pyscf.grad.uccsd.Gradients):
    def kernel(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def grad_elec(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
