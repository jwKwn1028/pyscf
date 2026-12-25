# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf import scf as scf
from pyscf import dft as dft
from pyscf import df as df
from pyscf.dft import numint as numint
from pyscf.solvent import ddcosmo as ddcosmo
from pyscf.solvent.grad import ddcosmo_grad as ddcosmo_grad
from pyscf.solvent._attach_solvent import _Solvation as _Solvation
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad import rks as _rks_rks_grad
from pyscf.grad import tdrks as _tdrks_tdrks_grad
from pyscf.grad import tduks as _tduks_tduks_grad
from pyscf.scf import cphf as cphf
from pyscf.scf import ucphf as ucphf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
rks_grad = _rks_rks_grad
tdrks_grad = _tdrks_tdrks_grad
tduks_grad = _tduks_tduks_grad
def make_grad_object(td_base_method: Incomplete) -> WithSolventGrad: ...
def tdrhf_grad_elec(td_grad: Incomplete, x_y: Incomplete, singlet: bool = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def tdrks_grad_elec(td_grad: Incomplete, x_y: Incomplete, singlet: bool = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def tduhf_grad_elec(td_grad: Incomplete, x_y: Incomplete, atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def tduks_grad_elec(td_grad: Incomplete, x_y: Incomplete, atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def _grad_solvent(pcmobj: Incomplete, dm0: _ArrayLike, dmz1doo: Incomplete, dmxpy: Incomplete, singlet: bool = ...) -> Incomplete: ...
def _grad_nn(pcmobj: Incomplete, r_vdw: Incomplete, ui: Incomplete, ylm_1sph: Incomplete, cached_pol: Incomplete, L: Incomplete) -> _Array: ...
def _grad_ne(pcmobj: Incomplete, dm: _ArrayLike, r_vdw: Incomplete, ui: Incomplete, ylm_1sph: Incomplete, cached_pol: Incomplete, L: Incomplete) -> Incomplete: ...
def _grad_ee(pcmobj: Incomplete, dm1: Incomplete, dm2: Incomplete, r_vdw: Incomplete, ui: Incomplete, ylm_1sph: Incomplete, cached_pol: Incomplete, L: Incomplete) -> Incomplete: ...

class WithSolventGrad:
    _keys: set[Any]
    de_solute: Incomplete
    de_solvent: Incomplete
    de: Incomplete
    def __init__(self, grad_method: Incomplete) -> None: ...
    def undo_solvent(self) -> Incomplete: ...
    def grad_elec(self, xy: Incomplete, singlet: Incomplete, atmlst: Sequence[int] | _Array | None = ...) -> Incomplete: ...
    def kernel(self, *args: Any, dm: _ArrayLike | None = ..., **kwargs: Any) -> Incomplete: ...
    def _finalize(self) -> None: ...
