# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.mp.mp2
import pyscf.mp.romp2
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import df as df
from pyscf.mp import dfump2 as dfump2
from pyscf.mp import dfmp2 as dfmp2
from pyscf.mp.romp2 import ROMP2 as ROMP2
from pyscf.mp.romp2 import add_singles as add_singles
from pyscf.mp.romp2 import WITH_T2 as WITH_T2
from pyscf import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(mp: pyscf.mp.mp2.MP2Base, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., eris: Incomplete = ..., with_t2: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, Incomplete]: ...

class DFROMP2(pyscf.mp.romp2.ROMP2):
    _keys: Incomplete
    force_outcore: Incomplete
    with_df: Incomplete
    e_corr_singles: float | None
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ..., ovL: Incomplete = ..., ovL_to_save: Incomplete = ...) -> Incomplete: ...
    def init_amps(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., eris: Incomplete = ..., with_t2: Incomplete = ...) -> tuple[_Array, Incomplete]: ...
    def split_mo_coeff(self, mo_coeff: _ArrayLike | None = ...) -> list[Any]: ...
    def split_mo_energy(self, mo_energy: _ArrayLike | None = ...) -> list[Any]: ...
    def split_mo_occ(self, mo_occ: _ArrayLike | None = ...) -> list[Any]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Incomplete: ...
