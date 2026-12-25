# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.mp.dfmp2_native
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import scf as scf
from pyscf import df as df
from pyscf.scf import ucphf as ucphf
from pyscf.mp.dfmp2_native import DFRMP2 as DFRMP2
from pyscf.mp.dfmp2_native import ints3c_cholesky as ints3c_cholesky
from pyscf.mp.dfmp2_native import orbgrad_from_Gamma as orbgrad_from_Gamma

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def emp2_uhf(intsfiles: Incomplete, mo_energy: _ArrayLike, frozen_mask: Incomplete, logger: Incomplete, ps: Incomplete = ..., pt: Incomplete = ...) -> Incomplete: ...
def make_rdm1(mp2: Incomplete, relaxed: Incomplete, logger: Incomplete = ...) -> _Array: ...
def ump2_densities_contribs(intsfiles: Incomplete, mo_energy: _ArrayLike, frozen_mask: Incomplete, max_memory: float, logger: Incomplete, calcGamma: Incomplete = ..., auxmol: Incomplete = ..., ps: Incomplete = ..., pt: Incomplete = ...) -> tuple[_Array, Incomplete]: ...
def fock_response_uhf(mf: pyscf.scf.hf.SCF, dm: _ArrayLike, full: Incomplete = ...) -> list[Any]: ...
def solve_cphf_uhf(mf: pyscf.scf.hf.SCF, Lvo: Incomplete, max_cycle: int, tol: float, logger: pyscf.lib.logger.Logger) -> Incomplete: ...

class DFUMP2(pyscf.mp.dfmp2_native.DFRMP2):
    cphf_max_cycle: Incomplete
    pt: Incomplete
    ps: Incomplete
    e_corr: Incomplete
    _intsfile: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    verbose: Incomplete
    e_scf: Incomplete
    nmo: Incomplete
    nocc: _Array
    mo_energy: _Array
    mo_coeff: _Array
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., auxbasis: Incomplete = ...) -> None: ...
    def dump_flags(self, logger: pyscf.lib.logger.Logger | None = ...) -> None: ...
    def calculate_energy(self) -> Incomplete: ...
    def make_rdm1(self, relaxed: Incomplete = ..., ao_repr: Incomplete = ...) -> _Array: ...
    def make_natorbs(self, rdm1_mo: Incomplete = ..., relaxed: Incomplete = ...) -> tuple[_Array, _Array]: ...
    def calculate_integrals_(self) -> None: ...
    def delete(self) -> None: ...
    def nuc_grad_method(self) -> Incomplete: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...

class SCSDFUMP2(DFUMP2):
    pt: Incomplete
    ps: Incomplete
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, ps: Incomplete = ..., pt: Incomplete = ..., *args: Any, **kwargs: Any) -> None: ...
    def dump_flags(self, logger: Incomplete = ...) -> None: ...
MP2 = DFUMP2
UMP2 = DFUMP2
DFMP2 = DFUMP2
SCSMP2 = SCSDFUMP2
SCSUMP2 = SCSDFUMP2
SCSDFMP2 = SCSDFUMP2
