# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable, Literal, overload
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.soscf.ciah

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.soscf import ciah as ciah
from pyscf.soscf import bfgs as bfgs
from pyscf.lo import orth as orth
from pyscf.lo.cholesky import cholesky_mos as cholesky_mos
from pyscf.lo.stability import stability_newton as stability_newton
from pyscf.lo.stability import stability_loop as stability_loop
from pyscf.tools import mo_mapping as mo_mapping

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(localizer: Incomplete, mo_coeff: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
def dipole_integral(mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, charge_center: Incomplete = ...) -> _Array: ...
def atomic_init_guess(mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, kpt: _ArrayLike | None = ...) -> _Array: ...

class OrbitalLocalizer(pyscf.lib.misc.StreamObject, pyscf.soscf.ciah.CIAHOptimizerMixin):
    conv_tol: float
    max_cycle: Incomplete
    max_iters: Incomplete
    ah_max_cycle: Incomplete
    init_guess: str
    algorithm: str
    maximize: Incomplete
    _keys: set[Any]
    mo_coeff: Incomplete
    stdout: Incomplete
    mol: pyscf.gto.mole.MoleBase
    def __init__(self, mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike) -> None: ...
    def rotate_orb(self, u: Incomplete = ...) -> Incomplete: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    def get_init_guess(self, key: bool | str = ...) -> Incomplete: ...
    def init_guess_by_atomic(self) -> _Array: ...
    def init_guess_by_cholesky(self) -> Incomplete: ...
    def sort_orb(self, u: Incomplete) -> Incomplete: ...
    def stability(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ...) -> Incomplete: ...
    @overload
    def stability_loop(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: Literal[False] = ..., max_cycle: int = ..., backend: str = ...) -> _Array: ...
    @overload
    def stability_loop(self, verbose: int | pyscf.lib.logger.Logger | None = ..., *, return_status: Literal[True], max_cycle: int = ..., backend: str = ...) -> tuple[_Array, bool]: ...
    @overload
    def stability_loop(self, verbose: int | pyscf.lib.logger.Logger | None, return_status: Literal[True], max_cycle: int = ..., backend: str = ...) -> tuple[_Array, bool]: ...
    @overload
    def stability_loop(self, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ..., max_cycle: int = ..., backend: str = ...) -> _Array | tuple[_Array, bool]: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...

class OrbitalLocalizerComplex(OrbitalLocalizer, pyscf.soscf.ciah.CIAHOptimizerMixinComplex):
    mo_coeff: _Array
    verbose: Incomplete
    stdout: Incomplete
    def __init__(self, mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike) -> None: ...

class Boys(OrbitalLocalizer):
    conv_tol_grad: float | None
    max_iters: int
    verbose: int
    max_cycle: int
    def gen_g_hop(self, u: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_grad(self, u: Incomplete = ..., dip: Incomplete = ...) -> Incomplete: ...
    def cost_function(self, u: Incomplete = ...) -> _Array: ...
FB = Boys
BF = Boys
