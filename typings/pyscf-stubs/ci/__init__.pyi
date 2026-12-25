# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.cc.qcisd
import pyscf.ci.cisd
import pyscf.ci.gcisd
import pyscf.ci.ucisd
import pyscf.scf.hf

from pyscf import scf as scf
from pyscf.ci import cisd as cisd
from pyscf.ci import ucisd as ucisd
from pyscf.ci import gcisd as gcisd
from pyscf.cc import qcisd as qcisd

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def CISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[int] | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.ci.cisd.CISD: ...
def RCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.ci.cisd.RCISD: ...
def UCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.ci.ucisd.UCISD: ...
def GCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.ci.gcisd.GCISD: ...
def QCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.qcisd.QCISD | Any: ...
def RQCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.cc.qcisd.QCISD | Any: ...
