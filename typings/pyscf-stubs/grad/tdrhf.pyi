# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.rhf
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.tdscf.rhf

from pyscf import gto as gto
from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.scf import cphf as cphf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
def grad_elec(td_grad: Incomplete, x_y: Incomplete, singlet: bool = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
def as_scanner(td_grad: Incomplete, state: Incomplete = ...) -> Incomplete: ...

class TDSCF_GradScanner(pyscf.lib.misc.GradScanner):
    _keys: set[Any]
    state: Incomplete
    def __init__(self, g: Incomplete, state: Incomplete) -> None: ...
    def __call__(self, mol_or_geom: Incomplete, state: Incomplete = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...
    @property
    def converged(self) -> bool: ...

class Gradients(pyscf.grad.rhf.GradientsBase):
    cphf_max_cycle: Incomplete
    cphf_conv_tol: float
    de: Incomplete
    atmlst: Incomplete
    state: Incomplete
    max_memory: Incomplete
    chkfile: Incomplete
    base: Incomplete
    mol: Incomplete
    stdout: Incomplete
    verbose: Incomplete
    def __init__(self, td: pyscf.tdscf.rhf.TDBase) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def grad_elec(self, xy: Incomplete, singlet: Incomplete, atmlst: Sequence[int] | _Array | None = ...) -> _Array: ...
    def kernel(self, xy: Incomplete = ..., state: int | None = ..., singlet: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ...) -> Incomplete: ...
    def grad_nuc(self, mol: pyscf.gto.mole.MoleBase | None = ..., atmlst: Sequence[int] | _Array | None = ...) -> Incomplete: ...
    def _finalize(self) -> None: ...
    def as_scanner(self, state: Incomplete = ...) -> Incomplete: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
