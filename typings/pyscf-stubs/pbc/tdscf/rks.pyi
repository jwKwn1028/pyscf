# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.tdscf.rhf
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.pbc import dft as dft
from pyscf.tdscf import rks as rks
from pyscf.pbc.tdscf import rhf as rhf
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.pbc.tdscf.rhf import TDHF as _TDHF_RPA
from pyscf.pbc.tdscf.rhf import TDHF as _TDHF_TDRKS
from pyscf.pbc.tdscf.rhf import TDHF as _TDHF_TDDFT

_Array: TypeAlias = NDArray[Any]

gamma_point = _is_zero_gamma_point
RPA = _TDHF_RPA
TDRKS = _TDHF_TDRKS
TDDFT = _TDHF_TDDFT
def tddft(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.pbc.tdscf.rhf.TDHF: ...

class TDA(pyscf.pbc.tdscf.rhf.TDA):
    ...

class CasidaTDDFT(pyscf.pbc.tdscf.rhf.TDHF):
    def _gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[Incomplete, list[Any]]: ...
TDDFTNoHybrid = CasidaTDDFT
