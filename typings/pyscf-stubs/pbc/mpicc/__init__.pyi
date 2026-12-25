# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.mpicc.kccsd_rhf
import pyscf.scf.hf

from pyscf.pbc.cc import ccsd as ccsd

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def KRCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.mpicc.kccsd_rhf.RCCSD: ...
KCCSD = KRCCSD
