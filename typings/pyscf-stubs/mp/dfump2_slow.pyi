# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.mp.dfump2
import pyscf.mp.mp2
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.mp import dfump2 as dfump2

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(mp: pyscf.mp.mp2.MP2Base, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., eris: Incomplete = ..., with_t2: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, Incomplete]: ...

class DFUMP2(pyscf.mp.dfump2.DFUMP2):
    _scf: pyscf.scf.hf.SCF
    def init_amps(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., eris: Incomplete = ..., with_t2: Incomplete = ...) -> tuple[_Array, Incomplete]: ...
UMP2 = DFUMP2
