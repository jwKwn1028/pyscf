# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.rks
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.scf import addons as addons
from pyscf.grad import rks as _rks_rks_grad
from pyscf.grad import rohf as _rohf_rohf_grad
from pyscf.grad import uhf as _uhf_uhf_grad
from pyscf.grad import uks as _uks_uks_grad
from pyscf import dft as dft

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
rohf_grad = _rohf_rohf_grad
uhf_grad = _uhf_uhf_grad
uks_grad = _uks_uks_grad

class Gradients(pyscf.grad.rks.Gradients):
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> _Array: ...
    def make_rdm1e(self, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike) -> _Array: ...
    def grad_elec(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ...) -> Incomplete: ...
    def _tag_rdm1(self, dm: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
Grad = Gradients
