# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf.lib import logger as logger

_ArrayLike: TypeAlias = ArrayLike

def _vdot_real(a: Incomplete, b: Incomplete) -> Incomplete: ...
def _lbfgs_two_loop(g: Incomplete, s_list: Incomplete, y_list: Incomplete, rho_list: Incomplete, h0_scale: Incomplete = ...) -> Incomplete: ...
def rotate_orb_cc(localizer: Incomplete, u0: _ArrayLike, conv_tol_grad: float | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., maximize: bool = ..., m: int = ..., c1: float = ..., max_ls: int = ..., ls_shrink: float = ..., max_stepsize: float | None = ...) -> Incomplete: ...
