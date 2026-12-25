# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.ci.cisd
import pyscf.pbc.ci.kcis_rhf
import pyscf.scf.hf

from pyscf.pbc import scf as scf
from pyscf.pbc.ci import cisd as cisd
from pyscf.pbc.ci import kcis_rhf as kcis_rhf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def RCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.ci.cisd.RCISD: ...
CISD = RCISD
def UCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.ci.cisd.UCISD: ...
def GCISD(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.ci.cisd.GCISD: ...
def KCIS(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.ci.kcis_rhf.KCIS: ...
CIS = KCIS
