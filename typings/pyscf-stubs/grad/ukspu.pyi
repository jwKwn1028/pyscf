# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.uks
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.dft.ukspu import UKSpU as UKSpU
from pyscf.dft.rkspu import _set_U as _set_U
from pyscf.dft.rkspu import _make_minao_lo as _make_minao_lo
from pyscf.lo.iao import reference_mol as reference_mol
from pyscf.grad import uks as _uks_uks_grad
from pyscf.grad.rkspu import generate_first_order_local_orbitals as generate_first_order_local_orbitals

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

uks_grad = _uks_uks_grad
def _hubbard_U_deriv1(mf: pyscf.scf.hf.SCF, dm: _ArrayLike | None = ...) -> _Array: ...

class Gradients(pyscf.grad.uks.Gradients):
    _dE_U: _Array
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
