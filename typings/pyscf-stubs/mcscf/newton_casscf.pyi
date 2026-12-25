# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.mcscf.casci
import pyscf.mcscf.mc1step

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.mcscf import casci as casci
from pyscf.mcscf import mc1step as mc1step
from pyscf.mcscf import addons as addons
from pyscf.mcscf.casci import get_fock as get_fock
from pyscf.mcscf.casci import cas_natorb as cas_natorb
from pyscf.mcscf.casci import canonicalize as canonicalize
from pyscf import scf as scf
from pyscf.soscf import ciah as ciah

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _pack_ci_get_H(mc: pyscf.mcscf.casci.CASBase, mo: Incomplete, ci0: _ArrayLike) -> Incomplete: ...
def gen_g_hop(casscf: Incomplete, mo: Incomplete, ci0: _ArrayLike, eris: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, Incomplete, Incomplete, _Array]: ...
def extract_rotation(casscf: Incomplete, dr: Incomplete, u: Incomplete, ci0: _ArrayLike) -> tuple[Incomplete, Incomplete]: ...
def update_orb_ci(casscf: Incomplete, mo: Incomplete, ci0: _ArrayLike, eris: Incomplete, x0_guess: Incomplete = ..., conv_tol_grad: float = ..., max_stepsize: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, float, Incomplete, Incomplete]: ...
def kernel(casscf: Incomplete, mo_coeff: _ArrayLike, tol: float = ..., conv_tol_grad: float | None = ..., ci0: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., verbose: int | pyscf.lib.logger.Logger = ..., dump_chk: bool = ...) -> tuple[bool, Incomplete, Incomplete, Incomplete, Incomplete, Incomplete]: ...

class CASSCF(pyscf.mcscf.mc1step.CASSCF):
    _max_stepsize: Incomplete
    converged: Incomplete
    chk_ci: Incomplete
    chkfile: Incomplete
    internal_rotation: Incomplete
    kf_interval: Incomplete
    ah_start_cycle: Incomplete
    ah_max_cycle: Incomplete
    conv_tol_grad: Incomplete
    max_cycle_micro: Incomplete
    max_cycle_macro: Incomplete
    frozen: Incomplete
    def __init__(self, mf_or_mol: Incomplete, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., ci0: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ...) -> Incomplete: ...
    def casci(self, mo_coeff: _ArrayLike, ci0: _ArrayLike | None = ..., eris: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., envs: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def update_ao2mo(self, mo: Incomplete) -> Incomplete: ...
    def cas_natorb(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., sort: bool = ..., casdm1: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_meta_lowdin: Incomplete = ...) -> tuple[Incomplete, Incomplete, _Array]: ...
    def cas_natorb_(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., sort: bool = ..., casdm1: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_meta_lowdin: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
