# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.ccsd
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.cc import ccsd_t_rdm_slow as _ccsd_t_rdm_slow_ccsd_t_rdm
from pyscf.grad import ccsd as _ccsd_ccsd_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

ccsd_t_rdm = _ccsd_t_rdm_slow_ccsd_t_rdm
ccsd_grad = _ccsd_ccsd_grad
def grad_elec(cc_grad: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...

class Gradients(pyscf.grad.ccsd.Gradients):
    def grad_elec(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
