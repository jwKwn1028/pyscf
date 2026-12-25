# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.grad.ccsd
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.cc import ccsd as ccsd
from pyscf.cc import _ccsd as _ccsd
from pyscf.cc import uccsd_rdm as uccsd_rdm
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.scf import ucphf as ucphf
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad import ccsd as _ccsd_ccsd_grad
from pyscf.grad.mp2 import has_frozen_orbitals as has_frozen_orbitals
from pyscf.cc import uccsd as uccsd

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
ccsd_grad = _ccsd_ccsd_grad
def grad_elec(cc_grad: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., d1: Incomplete = ..., d2: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
def _response_dm1(mycc: pyscf.cc.ccsd.CCSDBase, Xvo: Incomplete, eris: Incomplete = ...) -> tuple[_Array, _Array]: ...
def _rdm2_mo2ao(mycc: pyscf.cc.ccsd.CCSDBase, d2: Incomplete, mo_coeff: _ArrayLike, fsave: Incomplete = ...) -> Incomplete: ...
def _cp(a: Incomplete) -> _Array: ...

class Gradients(pyscf.grad.ccsd.Gradients):
    def grad_elec(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., d1: Incomplete = ..., d2: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
