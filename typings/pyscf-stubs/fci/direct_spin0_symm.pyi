# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.fci.direct_spin0
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf import ao2mo as ao2mo
from pyscf.lib import logger as logger
from pyscf import symm as symm
from pyscf.scf.hf_symm import map_degeneracy as map_degeneracy
from pyscf.fci import cistring as cistring
from pyscf.fci import direct_spin0 as direct_spin0
from pyscf.fci import direct_spin1 as direct_spin1
from pyscf.fci import direct_spin1_symm as direct_spin1_symm
from pyscf.fci import addons as addons
from pyscf.fci.direct_spin1_symm import energy as energy
from pyscf.fci.direct_spin1_symm import kernel as kernel
from pyscf.fci.direct_spin0 import make_rdm1 as make_rdm1
from pyscf.fci.direct_spin0 import make_rdm1s as make_rdm1s
from pyscf.fci.direct_spin0 import make_rdm12 as make_rdm12
from pyscf.fci.direct_spin0 import trans_rdm1s as trans_rdm1s
from pyscf.fci.direct_spin0 import trans_rdm1 as trans_rdm1
from pyscf.fci.direct_spin0 import trans_rdm12 as trans_rdm12

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libfci: Incomplete
def contract_2e(eri: Incomplete, fcivec: _ArrayLike, norb: int, nelec: int | Sequence[int], link_index: Incomplete = ..., orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ...) -> _Array: ...
def get_init_guess(norb: int, nelec: int | Sequence[int], nroots: int, hdiag: Incomplete, orbsym: _ArrayLike, wfnsym: Incomplete = ...) -> list[Any]: ...
def get_init_guess_cyl_sym(norb: int, nelec: int | Sequence[int], nroots: int, hdiag: Incomplete, orbsym: _ArrayLike, wfnsym: Incomplete = ...) -> list[Any]: ...

class FCISolver(pyscf.fci.direct_spin0.FCISolver):
    sym_allowed_idx: Incomplete
    def __init__(self, mol: pyscf.gto.mole.MoleBase | None = ..., **kwargs: Any) -> None: ...
    def contract_2e(self, eri: Incomplete, fcivec: _ArrayLike, norb: int, nelec: int | Sequence[int], link_index: Incomplete = ..., orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
    def get_init_guess(self, norb: int, nelec: int | Sequence[int], nroots: int, hdiag: Incomplete, orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ...) -> list[Any]: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def make_hdiag(self, h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], compress: bool = ...) -> Incomplete: ...
    def pspace(self, h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], hdiag: Incomplete, np: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
    def contract_1e(self, f1e: Incomplete, fcivec: _ArrayLike, norb: int, nelec: int | Sequence[int], link_index: Incomplete = ..., **kwargs: Any) -> _Array: ...
    def contract_ss(self, fcivec: _ArrayLike, norb: int, nelec: int | Sequence[int]) -> Incomplete: ...
    def guess_wfnsym(self, norb: int, nelec: int | Sequence[int], fcivec: _ArrayLike | None = ..., orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
    def kernel(self, h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], ci0: _ArrayLike | None = ..., tol: float | None = ..., lindep: float | None = ..., max_cycle: int | None = ..., max_space: int | None = ..., nroots: int | None = ..., davidson_only: Incomplete = ..., pspace_size: Incomplete = ..., orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ..., ecore: Incomplete = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...
    def absorb_h1e(self, h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], fac: Incomplete = ...) -> _Array: ...
    def spin_square(self, fcivec: _ArrayLike, norb: int, nelec: int | Sequence[int]) -> tuple[Incomplete, Incomplete]: ...
FCI = FCISolver
