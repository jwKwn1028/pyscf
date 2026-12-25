# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.ao2mo import _ao2mo as _ao2mo

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

BLOCK: int
def full(eri_ao: _ArrayLike, mo_coeff: _ArrayLike, verbose: int | pyscf.lib.logger.Logger = ..., compact: bool = ..., **kwargs: Any) -> _Array: ...
def general(eri_ao: _ArrayLike, mo_coeffs: Incomplete, verbose: int | pyscf.lib.logger.Logger = ..., compact: bool = ..., **kwargs: Any) -> _Array: ...
def half_e1(eri_ao: _ArrayLike, mo_coeffs: Sequence[_Array], compact: bool = ...) -> _Array: ...
def iden_coeffs(mo1: Incomplete, mo2: Incomplete) -> bool: ...
def _conc_mos(moi: Incomplete, moj: Incomplete, compact: bool = ...) -> tuple[str, Incomplete, _Array, Incomplete]: ...
