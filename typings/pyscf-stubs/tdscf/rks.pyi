# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.grad.tdrhf
import pyscf.grad.tdrks
import pyscf.scf.hf
import pyscf.tdscf.rhf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import symm as symm
from pyscf.tdscf import rhf as rhf
from pyscf.tdscf._lr_eig import eigh as _eigh_lr_eigh
from pyscf.dft.rks import KohnShamDFT as KohnShamDFT
from pyscf import dft as dft

_Array: TypeAlias = NDArray[Any]

lr_eigh = _eigh_lr_eigh
def tddft(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> TDDFT: ...

class TDA(pyscf.tdscf.rhf.TDA):
    wfnsym: str | None
    frozen: int | Sequence[int]
    def Gradients(self) -> pyscf.grad.tdrhf.Gradients: ...

class TDDFT(pyscf.tdscf.rhf.TDHF):
    def Gradients(self) -> pyscf.grad.tdrks.Gradients: ...

class CasidaTDDFT(TDDFT, TDA):
    xy: Incomplete
    wfnsym: str | None
    frozen: int | Sequence[int]
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[Incomplete, list[Any]]: ...

class dRPA(CasidaTDDFT):
    wfnsym: str | None
    frozen: int | Sequence[int]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...

class dTDA(TDA):
    wfnsym: str | None
    frozen: int | Sequence[int]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...
RPA = TDDFT
TDRKS = TDDFT
TDDFTNoHybrid = CasidaTDDFT
TDH = dRPA
