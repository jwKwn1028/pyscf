# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.cc.ccsd
import pyscf.cc.gccsd
import pyscf.cc.qcisd
import pyscf.cc.rccsdtq
import pyscf.cc.uccsd
import pyscf.cc.uccsdt
import pyscf.scf.hf

from pyscf.cc import ccsd as ccsd
from pyscf.cc import ccsd_lambda as ccsd_lambda
from pyscf.cc import ccsd_rdm as ccsd_rdm
from pyscf.cc import addons as addons
from pyscf.cc import rccsd as rccsd
from pyscf.cc import uccsd as uccsd
from pyscf.cc import gccsd as gccsd
from pyscf.cc import eom_rccsd as eom_rccsd
from pyscf.cc import eom_uccsd as eom_uccsd
from pyscf.cc import eom_gccsd as eom_gccsd
from pyscf.cc import qcisd as qcisd
from pyscf.cc import rccsdt as rccsdt
from pyscf.cc import rccsdt_highm as rccsdt_highm
from pyscf.cc import uccsdt as uccsdt
from pyscf.cc import uccsdt_highm as uccsdt_highm
from pyscf.cc import rccsdtq as rccsdtq
from pyscf.cc import rccsdtq_highm as rccsdtq_highm
from pyscf import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def CCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.ccsd.CCSDBase: ...
def RCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.ccsd.CCSD: ...
def UCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.uccsd.UCCSD: ...
def GCCSD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.gccsd.GCCSD: ...
def QCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.qcisd.QCISD | Any: ...
def RQCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.qcisd.QCISD | Any: ...
def FNOCCSD(mf: pyscf.scf.hf.SCF, thresh: float = ..., pct_occ: float | None = ..., nvir_act: int | None = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.cc.ccsd.CCSDBase: ...
def BCCD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., u: Incomplete = ..., conv_tol_normu: Incomplete = ..., max_cycle: int = ..., diis: bool = ..., canonicalization: bool = ...) -> Incomplete: ...
def CCSDT(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., compact_tamps: bool = ...) -> pyscf.cc.ccsd.CCSDBase: ...
def RCCSDT(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., compact_tamps: bool = ...) -> pyscf.cc.ccsd.CCSDBase: ...
def UCCSDT(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., compact_tamps: bool = ...) -> pyscf.cc.uccsdt.UCCSDT: ...
def CCSDTQ(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., compact_tamps: bool = ...) -> pyscf.cc.rccsdtq.RCCSDTQ: ...
def RCCSDTQ(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., compact_tamps: bool = ...) -> pyscf.cc.rccsdtq.RCCSDTQ: ...
