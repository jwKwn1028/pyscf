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
from pyscf.lib import logger as logger
from pyscf.grad import rks as _rks_rks_grad
from pyscf.grad import uks as _uks_uks_grad
from pyscf.df.grad import rhf as _rhf_df_rhf_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
uks_grad = _uks_uks_grad
df_rhf_grad = _rhf_df_rhf_grad
def get_veff(ks_grad: Incomplete, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> _Array: ...

class Gradients(pyscf.grad.uks.Gradients):
    auxbasis_response: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> Incomplete: ...
    def get_jk(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., with_j: bool = ..., with_k: bool = ..., omega: float | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> Incomplete: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> Incomplete: ...
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
Grad = Gradients
