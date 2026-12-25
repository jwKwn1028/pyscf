# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.scf.hf
import pyscf.tdscf.rhf

from pyscf import scf as scf
from pyscf.tdscf import rhf as rhf
from pyscf.tdscf import uhf as uhf
from pyscf.tdscf import ghf as ghf
from pyscf.tdscf import dhf as dhf
from pyscf.tdscf.rhf import TDHF as _TDHF_TDRHF
from pyscf.tdscf.uhf import TDHF as _TDHF_TDUHF
from pyscf.tdscf.ghf import TDHF as _TDHF_TDGHF
from pyscf.dft.rks import KohnShamDFT as KohnShamDFT
from pyscf.tdscf import rks as rks
from pyscf.tdscf import uks as uks
from pyscf.tdscf import gks as gks
from pyscf.tdscf import dks as dks
from pyscf.tdscf.rks import TDDFT as _TDDFT_TDRKS
from pyscf.tdscf.uks import TDDFT as _TDDFT_TDUKS
from pyscf.tdscf.gks import TDDFT as _TDDFT_TDGKS

_Array: TypeAlias = NDArray[Any]

TDRHF = _TDHF_TDRHF
TDUHF = _TDHF_TDUHF
TDGHF = _TDHF_TDGHF
TDRKS = _TDDFT_TDRKS
TDUKS = _TDDFT_TDUKS
TDGKS = _TDDFT_TDGKS
def TDHF(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.tdscf.rhf.TDBase: ...
def TDA(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.tdscf.rhf.TDBase: ...
def TDDFT(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.tdscf.rhf.TDBase: ...
TD = TDDFT
def RPA(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.tdscf.rhf.TDBase: ...
def dRPA(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.tdscf.rhf.TDBase: ...
def dTDA(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.tdscf.rhf.TDBase: ...
