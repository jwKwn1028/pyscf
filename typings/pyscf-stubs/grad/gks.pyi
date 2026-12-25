# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.ghf
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.grad import ghf as _ghf_ghf_grad
from pyscf.grad import rks as _rks_rks_grad
from pyscf.grad import uks as _uks_uks_grad
from pyscf import dft as dft

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

ghf_grad = _ghf_ghf_grad
rks_grad = _rks_rks_grad
uks_grad = _uks_uks_grad
def get_veff(ks_grad: Incomplete, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete, _Array]: ...

class Gradients(pyscf.grad.ghf.Gradients):
    nlcgrids: Incomplete
    grids: Incomplete
    grid_response: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> Incomplete: ...
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete, _Array]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
Grad = Gradients
