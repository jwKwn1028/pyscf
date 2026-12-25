# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.cc.ccsd
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf import symm as symm
from pyscf.lib import logger as logger
from pyscf.cc import _ccsd as _ccsd

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def _sort_eri(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, nocc: int | Sequence[int], nvir: int, vvop: Incomplete, log: pyscf.lib.logger.Logger) -> _Array: ...
def _sort_t2_vooo_(mycc: pyscf.cc.ccsd.CCSDBase, orbsym: _ArrayLike, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> tuple[Incomplete, Incomplete, _Array, _Array, Incomplete, Incomplete]: ...
def _irrep_argsort(orbsym: _ArrayLike) -> _Array: ...
