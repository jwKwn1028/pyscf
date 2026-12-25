# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.tdscf.uhf
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.pbc import dft as dft
from pyscf.tdscf import uks as uks
from pyscf.pbc.tdscf.uhf import TDA as TDA
from pyscf.pbc.tdscf.uhf import TDHF as _TDHF_TDDFT
from pyscf.pbc.tdscf.uhf import TDHF as _TDHF_RPA
from pyscf.pbc.tdscf.uhf import TDHF as _TDHF_TDUKS

_Array: TypeAlias = NDArray[Any]

TDDFT = _TDHF_TDDFT
RPA = _TDHF_RPA
TDUKS = _TDHF_TDUKS
def tddft(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.pbc.tdscf.uhf.TDHF: ...

class CasidaTDDFT(pyscf.pbc.tdscf.uhf.TDHF):
    def _gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, _Array]: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[_Array, Incomplete]: ...
TDDFTNoHybrid = CasidaTDDFT
