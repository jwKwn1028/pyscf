# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.df.grad.uks
import pyscf.gto.mole

from pyscf.df.grad import uks as uks
from pyscf.grad import rohf as rohf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike


class Gradients(pyscf.df.grad.uks.Gradients):
    def make_rdm1e(self, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike) -> _Array: ...
    def _tag_rdm1(self, dm: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
Grad = Gradients
