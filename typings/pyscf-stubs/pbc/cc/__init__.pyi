# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.cc.ccsd
import pyscf.pbc.cc.kccsd
import pyscf.pbc.cc.kccsd_rhf
import pyscf.pbc.cc.kccsd_uhf
import pyscf.scf.hf

from pyscf.pbc.cc import ccsd as ccsd
from pyscf.pbc.cc import kccsd_rhf as _kccsd_rhf_krccsd
from pyscf.pbc.cc import kccsd_uhf as _kccsd_uhf_kuccsd
from pyscf.pbc.cc import kccsd as _kccsd_kgccsd
from pyscf.pbc.cc import eom_kccsd_rhf as eom_kccsd_rhf
from pyscf.pbc.cc import eom_kccsd_uhf as eom_kccsd_uhf
from pyscf.pbc.cc import eom_kccsd_ghf as eom_kccsd_ghf
from pyscf.pbc.cc.kccsd_rhf_ksymm import KsymAdaptedRCCSD as KsymAdaptedRCCSD

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

krccsd = _kccsd_rhf_krccsd
kuccsd = _kccsd_uhf_kuccsd
kgccsd = _kccsd_kgccsd
def RCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.cc.ccsd.RCCSD: ...
CCSD = RCCSD
def UCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.cc.ccsd.UCCSD: ...
def GCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.cc.ccsd.GCCSD: ...
def KGCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.cc.kccsd.GCCSD: ...
def KRCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.cc.kccsd_rhf.RCCSD: ...
KCCSD = KRCCSD
def KUCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.cc.kccsd_uhf.KUCCSD: ...
