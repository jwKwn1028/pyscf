# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole
import pyscf.pbc.grad.rhf

from pyscf.pbc.grad import rhf as rhf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike


class Gradients(pyscf.pbc.grad.rhf.Gradients):
    grids: Incomplete
    def get_stress(self) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
