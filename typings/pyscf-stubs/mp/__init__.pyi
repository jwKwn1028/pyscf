# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.mp.gmp2
import pyscf.mp.mp2
import pyscf.mp.romp2
import pyscf.mp.ump2
import pyscf.scf.hf

from pyscf import scf as scf
from pyscf.mp import mp2 as mp2
from pyscf.mp import dfmp2 as dfmp2
from pyscf.mp import ump2 as ump2
from pyscf.mp import dfump2 as dfump2
from pyscf.mp import dfromp2 as dfromp2
from pyscf.mp import romp2 as romp2
from pyscf.mp import gmp2 as gmp2
from pyscf.mp import dfgmp2 as dfgmp2
from pyscf.mp import cabs as cabs

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def MP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.mp.mp2.MP2Base: ...
def RMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.mp.mp2.RMP2: ...
def UMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.mp.ump2.UMP2: ...
def ROMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.mp.romp2.ROMP2: ...
def GMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.mp.gmp2.GMP2: ...
