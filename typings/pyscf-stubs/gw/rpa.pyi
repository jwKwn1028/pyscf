# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.mp.dfmp2
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf import df as df
from pyscf import scf as scf
from pyscf.mp import dfmp2 as dfmp2
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]

def kernel(rpa: Incomplete, eris: Incomplete = ..., nw: Incomplete = ..., x0: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete]: ...
def make_dielectric_matrix(omega: float, e_ov: Incomplete, f_ov: Incomplete, eris: Incomplete, blksize: int | None = ...) -> _Array: ...
def _get_scaled_legendre_roots(nw: Incomplete, x0: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
def _get_clenshaw_curtis_roots(nw: Incomplete) -> tuple[_Array, _Array]: ...

class RPA(pyscf.mp.dfmp2.DFRMP2):
    _scf: pyscf.scf.hf.SCF
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def kernel(self, eris: Incomplete = ..., nw: Incomplete = ..., x0: Incomplete = ...) -> Incomplete: ...
    def _finalize(self) -> None: ...
    def get_e_hf(self) -> Incomplete: ...
    def make_e_ov(self) -> Incomplete: ...
    def make_f_ov(self) -> Incomplete: ...
    def make_dielectric_matrix(self, omega: float, e_ov: Incomplete = ..., f_ov: Incomplete = ..., eris: Incomplete = ..., max_memory: float | None = ..., blksize: int | None = ...) -> _Array: ...
dRPA = RPA
DirectRPA = RPA
