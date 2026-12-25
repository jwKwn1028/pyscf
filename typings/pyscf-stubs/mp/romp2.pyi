# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.mp.dfromp2
import pyscf.mp.mp2
import pyscf.mp.ump2
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.mp import ump2 as ump2
from pyscf.mp import mp2 as _mp2_mp2_base
from pyscf import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

mp2_base = _mp2_mp2_base
WITH_T2: bool
def semi_canonicalize(mf: pyscf.scf.hf.SCF, verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, _Array, list[Any]]: ...
def singles_amps(mp: pyscf.mp.mp2.MP2Base, fock_semi: Incomplete = ...) -> Incomplete: ...
def e_singles(mp: pyscf.mp.mp2.MP2Base, fock_semi: Incomplete = ...) -> Incomplete: ...
def add_singles(mp: pyscf.mp.mp2.MP2Base, e_corr: Incomplete) -> _Array: ...
def kernel(mp: pyscf.mp.mp2.MP2Base, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., eris: Incomplete = ..., with_t2: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, Incomplete]: ...

class ROMP2(pyscf.mp.ump2.UMP2):
    _keys: Incomplete
    include_singles: bool
    mo_coeff: Incomplete
    mo_energy: Incomplete
    mo_occ: Incomplete
    fock_semi: Incomplete
    _scf: Incomplete
    e_corr_singles: float | None
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...
    def get_e_hf(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def _reference_is_canonical(self) -> bool: ...
    def kernel(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., eris: Incomplete = ..., with_t2: Incomplete = ...) -> Incomplete: ...
    def init_amps(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., eris: Incomplete = ..., with_t2: Incomplete = ...) -> tuple[_Array, Incomplete]: ...
    def density_fit(self, auxbasis: Incomplete = ..., with_df: Incomplete = ...) -> pyscf.mp.dfromp2.DFROMP2: ...
    def nuc_grad_method(self) -> Incomplete: ...
    def update_amps(self, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
