# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.uhf
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.grad import uhf as _uhf_uhf_grad
from pyscf.df.grad import rhf as _rhf_df_rhf_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

uhf_grad = _uhf_uhf_grad
df_rhf_grad = _rhf_df_rhf_grad

class Gradients(pyscf.grad.uhf.Gradients):
    auxbasis_response: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> Incomplete: ...
    def get_jk(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., with_j: bool = ..., with_k: bool = ..., omega: float | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> Incomplete: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
Grad = Gradients
