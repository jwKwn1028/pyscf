# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
import numpy as np
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.tdrhf
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.dft import numint as numint
from pyscf.grad import tdrhf as _tdrhf_tdrhf_grad
from pyscf.grad import tdrks as _tdrks_tdrks_grad
from pyscf.scf import ucphf as ucphf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

tdrhf_grad = _tdrhf_tdrhf_grad
tdrks_grad = _tdrks_tdrks_grad
def grad_elec(td_grad: Incomplete, x_y: Incomplete, atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
def _contract_xc_kernel(td_grad: Incomplete, xc_code: str | int | np.integer[Any], dmvo: Incomplete, dmoo: Incomplete = ..., with_vxc: bool = ..., with_kxc: bool = ..., max_memory: float = ...) -> tuple[_Array, Incomplete, Incomplete, Incomplete]: ...

class Gradients(pyscf.grad.tdrhf.Gradients):
    def grad_elec(self, xy: Incomplete, singlet: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
