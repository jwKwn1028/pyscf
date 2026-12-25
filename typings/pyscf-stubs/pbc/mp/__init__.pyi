# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.mp.kmp2
import pyscf.pbc.mp.mp2
import pyscf.scf.hf

from pyscf.pbc import scf as scf
from pyscf.pbc.mp import mp2 as mp2
from pyscf.pbc.mp import kmp2 as kmp2
from pyscf.pbc.mp import kmp2_ksymm as kmp2_ksymm
from pyscf.pbc.lib import kpts as _kpts_libkpts

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libkpts = _kpts_libkpts
def RMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.mp.mp2.RMP2: ...
MP2 = RMP2
def UMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.mp.mp2.UMP2: ...
def GMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.mp.mp2.GMP2: ...
def KRMP2(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.mp.kmp2.KMP2: ...
KMP2 = KRMP2
