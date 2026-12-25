# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.rks
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.grad import rks as _rks_rks_grad
from pyscf.dft.rkspu import _set_U as _set_U
from pyscf.dft.rkspu import _make_minao_lo as _make_minao_lo
from pyscf.lo.iao import reference_mol as reference_mol

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
def generate_first_order_local_orbitals(mol: pyscf.gto.mole.MoleBase, minao_ref: str = ...) -> Incomplete: ...
def _hubbard_U_deriv1(mf: pyscf.scf.hf.SCF, dm: _ArrayLike | None = ...) -> _Array: ...

class Gradients(pyscf.grad.rks.Gradients):
    _dE_U: _Array
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
