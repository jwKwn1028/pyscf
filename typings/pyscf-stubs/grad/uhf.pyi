# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.rhf
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
def grad_elec(mf_grad: pyscf.grad.rhf.GradientsBase, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ...) -> Incomplete: ...
def get_veff(mf_grad: pyscf.grad.rhf.GradientsBase, mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike) -> Incomplete: ...
def make_rdm1e(mo_energy: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike) -> _Array: ...

class Gradients(pyscf.grad.rhf.GradientsBase):
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> Incomplete: ...
    def make_rdm1e(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> _Array: ...
    def grad_elec(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
Grad = Gradients
