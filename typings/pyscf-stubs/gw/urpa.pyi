# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.mp.dfump2
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf import df as df
from pyscf import scf as scf
from pyscf.mp import dfump2 as dfump2
from pyscf.gw.rpa import RPA as RPA
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]

def make_dielectric_matrix(omega: float, e_ov: Incomplete, f_ov: Incomplete, eris: Incomplete, blksize: int | None = ...) -> _Array: ...

class URPA(pyscf.mp.dfump2.DFUMP2):
    _scf: pyscf.scf.hf.SCF
    def make_e_ov(self) -> list[Any]: ...
    def make_f_ov(self) -> list[Any]: ...
    def make_dielectric_matrix(self, omega: float, e_ov: Incomplete = ..., f_ov: Incomplete = ..., eris: Incomplete = ..., max_memory: float | None = ..., blksize: int | None = ...) -> _Array: ...
    def get_e_hf(self) -> Incomplete: ...
    def kernel(self, eris: Incomplete = ..., nw: Incomplete = ..., x0: Incomplete = ...) -> Incomplete: ...
    def _finalize(self) -> None: ...
