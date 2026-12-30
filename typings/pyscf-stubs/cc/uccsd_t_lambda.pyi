# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.cc.ccsd
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.cc import ccsd_lambda as ccsd_lambda
from pyscf.cc import uccsd_lambda as uccsd_lambda
from pyscf.cc import uccsd_t_blocked as uccsd_t_blocked

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete = ..., t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., max_cycle: int = ..., tol: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> tuple[bool, Incomplete, Incomplete]: ...
def make_intermediates(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
def update_lambda(mycc: pyscf.cc.ccsd.CCSDBase, t1: _ArrayLike, t2: _ArrayLike, l1: _ArrayLike, l2: _ArrayLike, eris: Incomplete = ..., imds: Incomplete = ...) -> tuple[tuple[_Array, _Array], tuple[_Array, _Array, _Array]]: ...
