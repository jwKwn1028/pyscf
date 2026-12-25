# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.ci.cisd
import pyscf.ci.gcisd
import pyscf.ci.ucisd
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.ci import cisd as cisd
from pyscf.ci import ucisd as ucisd
from pyscf.ci import gcisd as gcisd
from pyscf.pbc import mp as mp
from pyscf.pbc import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike


class RCISD(pyscf.ci.cisd.RCISD):
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...

class UCISD(pyscf.ci.ucisd.UCISD):
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...

class GCISD(pyscf.ci.gcisd.GCISD):
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
