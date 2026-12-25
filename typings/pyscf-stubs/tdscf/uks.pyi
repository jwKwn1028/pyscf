# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.grad.tdrhf
import pyscf.grad.tduks
import pyscf.scf.hf
import pyscf.tdscf.uhf

from pyscf import symm as symm
from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.tdscf import uhf as uhf
from pyscf.tdscf import rhf as rhf
from pyscf.tdscf._lr_eig import eigh as _eigh_lr_eigh
from pyscf.dft.rks import KohnShamDFT as KohnShamDFT
from pyscf import dft as dft

_Array: TypeAlias = NDArray[Any]

lr_eigh = _eigh_lr_eigh
def tddft(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> TDDFT: ...

class TDA(pyscf.tdscf.uhf.TDA):
    e: _Array
    def Gradients(self) -> pyscf.grad.tdrhf.Gradients: ...

class TDDFT(pyscf.tdscf.uhf.TDHF):
    e: _Array
    def Gradients(self) -> pyscf.grad.tduks.Gradients: ...

class CasidaTDDFT(TDDFT, TDA):
    xy: Incomplete
    e: _Array
    converged: Incomplete
    nstates: Incomplete
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, _Array]: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[_Array, Incomplete]: ...

class dRPA(CasidaTDDFT):
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...

class dTDA(TDA):
    xy: list[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...
RPA = TDDFT
TDUKS = TDDFT
TDDFTNoHybrid = CasidaTDDFT
TDH = dRPA
