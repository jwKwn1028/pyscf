# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.fci.selected_ci

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf.fci import direct_spin1 as direct_spin1
from pyscf.fci import direct_spin1_symm as direct_spin1_symm
from pyscf.fci import selected_ci as selected_ci
from pyscf.fci import addons as addons
from pyscf.fci.selected_ci import make_rdm1s as make_rdm1s
from pyscf.fci.selected_ci import make_rdm2s as make_rdm2s
from pyscf.fci.selected_ci import make_rdm1 as make_rdm1
from pyscf.fci.selected_ci import make_rdm2 as make_rdm2
from pyscf.fci.selected_ci import trans_rdm1s as trans_rdm1s
from pyscf.fci.selected_ci import trans_rdm1 as trans_rdm1

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libfci: Incomplete
def reorder4irrep(eri: Incomplete, norb: int, link_index: Incomplete, orbsym: _ArrayLike, offdiag: Incomplete = ...) -> tuple[_Array, Incomplete, _Array]: ...
def contract_2e(eri: Incomplete, civec_strs: Incomplete, norb: int, nelec: int | Sequence[int], link_index: Incomplete = ..., orbsym: _ArrayLike | None = ...) -> _Array: ...
def kernel(h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], ci0: _ArrayLike | None = ..., level_shift: float = ..., tol: float = ..., lindep: float = ..., max_cycle: int = ..., max_space: int = ..., nroots: int = ..., davidson_only: bool = ..., pspace_size: Incomplete = ..., orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ..., select_cutoff: Incomplete = ..., ci_coeff_cutoff: Incomplete = ..., ecore: Incomplete = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...

class SelectedCI(pyscf.fci.selected_ci.SelectedCI):
    _strs: Incomplete
    eci: Incomplete
    ci: Incomplete
    def contract_2e(self, eri: Incomplete, civec_strs: Incomplete, norb: int, nelec: int | Sequence[int], link_index: Incomplete = ..., orbsym: _ArrayLike | None = ..., **kwargs: Any) -> _Array: ...
    def get_init_guess(self, ci_strs: Incomplete, norb: int, nelec: int | Sequence[int], nroots: int, hdiag: Incomplete) -> list[Any]: ...
    def guess_wfnsym(self, norb: int, nelec: int | Sequence[int], fcivec: _ArrayLike | None = ..., orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
    def kernel(self, h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], ci0: _ArrayLike | None = ..., tol: float | None = ..., lindep: float | None = ..., max_cycle: int | None = ..., max_space: int | None = ..., nroots: int | None = ..., davidson_only: Incomplete = ..., pspace_size: Incomplete = ..., orbsym: _ArrayLike | None = ..., wfnsym: Incomplete = ..., ecore: Incomplete = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete]: ...
    def absorb_h1e(self, h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], fac: Incomplete = ...) -> _Array: ...
    def pspace(self, h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], hdiag: Incomplete = ..., np: Incomplete = ...) -> tuple[Incomplete, _Array]: ...
    def contract_1e(self, f1e: Incomplete, fcivec: _ArrayLike, norb: int, nelec: int | Sequence[int], link_index: Incomplete = ..., **kwargs: Any) -> _Array: ...
SCI = SelectedCI
