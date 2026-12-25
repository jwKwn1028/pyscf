# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

PI: Incomplete
def _get_K_opt_R_opt(solvent_obj: Incomplete) -> tuple[Incomplete, Incomplete]: ...
def _get_vind_pekar(solvent_obj: Incomplete, dms: _ArrayLike) -> tuple[Incomplete, Incomplete]: ...
def _check_state_dms(solvent_obj: Incomplete, dm: _ArrayLike) -> tuple[_Array, Incomplete]: ...
def kernel_ss_neq(solvent_obj: Incomplete, dm: _ArrayLike) -> tuple[Incomplete, Incomplete]: ...
def kernel_sa_neq(solvent_obj: Incomplete, dm: _ArrayLike) -> tuple[list[Any], Incomplete]: ...
def kernel_sa_eq(solvent_obj: Incomplete, dm: _ArrayLike) -> tuple[list[Any], Incomplete]: ...
_kernels: Incomplete
