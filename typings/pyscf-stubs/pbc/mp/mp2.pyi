# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole
import pyscf.mp.gmp2
import pyscf.mp.mp2
import pyscf.mp.ump2
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.mp import mp2 as mp2
from pyscf.mp import ump2 as ump2
from pyscf.mp import gmp2 as gmp2
from pyscf.pbc import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _gen_ao2mofn(mf: pyscf.scf.hf.SCF) -> Incomplete: ...

class RMP2(pyscf.mp.mp2.RMP2):
    _keys: set[Any]
    _scf: pyscf.scf.hf.SCF
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...

class UMP2(pyscf.mp.ump2.UMP2):
    _keys: set[Any]
    _scf: pyscf.scf.hf.SCF
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...

class GMP2(pyscf.mp.gmp2.GMP2):
    _keys: set[Any]
    _scf: pyscf.scf.hf.SCF
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
