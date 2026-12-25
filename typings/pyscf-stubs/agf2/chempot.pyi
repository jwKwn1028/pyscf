# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias

from pyscf import lib as lib
from pyscf.lib import logger as logger

_ArrayLike: TypeAlias = ArrayLike

def _objective(x: Incomplete, se: Incomplete, fock: _ArrayLike, nelec: int | Sequence[int], occupancy: Incomplete = ..., buf: Incomplete = ...) -> Incomplete: ...
def _gradient(x: Incomplete, se: Incomplete, fock: _ArrayLike, nelec: int | Sequence[int], occupancy: Incomplete = ..., buf: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
def binsearch_chempot(fock: _ArrayLike, nphys: int, nelec: int, occupancy: int = ...) -> tuple[Incomplete, Incomplete]: ...
def minimize_chempot(se: Incomplete, fock: _ArrayLike, nelec: int, occupancy: int = ..., x0: float = ..., tol: float = ..., maxiter: int = ..., jac: bool = ...) -> tuple[Incomplete, Incomplete]: ...
