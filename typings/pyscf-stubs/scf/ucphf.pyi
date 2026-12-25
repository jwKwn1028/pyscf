# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger

_ArrayLike: TypeAlias = ArrayLike

def solve(fvind: Callable[..., Any], mo_energy: _ArrayLike, mo_occ: _ArrayLike, h1: Incomplete, s1: Incomplete = ..., max_cycle: int = ..., tol: float = ..., hermi: int = ..., verbose: int | pyscf.lib.logger.Logger = ..., level_shift: float = ...) -> tuple[Incomplete, tuple[Incomplete, Incomplete] | Any]: ...
kernel = solve
def solve_nos1(fvind: Incomplete, mo_energy: _ArrayLike, mo_occ: _ArrayLike, h1: Incomplete, max_cycle: int = ..., tol: float = ..., hermi: int = ..., verbose: int | pyscf.lib.logger.Logger = ..., level_shift: float = ...) -> tuple[Incomplete, None]: ...
def solve_withs1(fvind: Incomplete, mo_energy: _ArrayLike, mo_occ: _ArrayLike, h1: Incomplete, s1: Incomplete, max_cycle: int = ..., tol: float = ..., hermi: int = ..., verbose: int | pyscf.lib.logger.Logger = ..., level_shift: float = ...) -> tuple[tuple[Incomplete, Incomplete], tuple[Incomplete, Incomplete]]: ...
