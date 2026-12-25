# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def prange(start: Incomplete, end: Incomplete, step: Incomplete) -> Incomplete: ...
def _dfnevpt2_eris_outcore(mc: Incomplete, mo_coeff: _ArrayLike, with_df: Incomplete) -> tuple[_Array, _Array, _Array, Incomplete]: ...
def _mem_usage(ncore: int | Sequence[int], ncas: int, nmo: int | Sequence[int]) -> tuple[Incomplete, Incomplete]: ...
def _ERIS(mc: Incomplete, mo: Incomplete, with_df: Incomplete, method: str = ..., *, allow_fallback: bool = ...) -> dict[Any, Any] | Any: ...
