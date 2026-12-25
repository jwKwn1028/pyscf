# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.mcpdft import _dms as _dms
from pyscf.fci import direct_spin1 as direct_spin1

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def fock_h1e_for_cas(mc: Incomplete, sa_casdm1: _ArrayLike, mo_coeff: _ArrayLike | None = ..., ncas: int | None = ..., ncore: int | None = ...) -> tuple[Incomplete, Incomplete]: ...
def make_fock_mcscf(mc: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: _ArrayLike | None = ..., weights: _ArrayLike | None = ...) -> _Array: ...
def diagonalize_safock(mc: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ...) -> Incomplete: ...
def safock_energy(mc: Incomplete, **kwargs: Any) -> tuple[Incomplete, _Array, None]: ...
def solve_safock(mc: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: _ArrayLike | None = ...) -> tuple[bool, Incomplete]: ...
