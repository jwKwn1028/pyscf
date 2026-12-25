# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.ci.cisd
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf.fci import cistring as cistring
from pyscf.fci import direct_spin1 as direct_spin1

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def contract_2e(eri: Incomplete, civec_strs: Incomplete, norb: int, nelec: int | Sequence[int], link_index: Incomplete = ...) -> _Array: ...
def enlarge_space(myci: pyscf.ci.cisd.CISD, civec_strs: Incomplete, eri: Incomplete, norb: int, nelec: int | Sequence[int]) -> tuple[_Array, Incomplete]: ...
def cre_des_linkstr(strs: Incomplete, norb: int, nelec: int | Sequence[int]) -> _Array: ...
def des_des_linkstr(strs: Incomplete, norb: int, nelec: int | Sequence[int]) -> _Array: ...
def make_hdiag(h1e: _ArrayLike, g2e: Incomplete, ci_strs: Incomplete, norb: int, nelec: int | Sequence[int]) -> _Array: ...
def kernel(h1e: _ArrayLike, eri: Incomplete, norb: int, nelec: int | Sequence[int], ecore: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> tuple[Incomplete, tuple[_Array, Incomplete]]: ...
def make_rdm1(civec_strs: Incomplete, norb: int, nelec: int | Sequence[int]) -> _Array: ...
def make_rdm2(civec_strs: Incomplete, norb: int, nelec: int | Sequence[int]) -> Incomplete: ...

class SelectedCI:
    conv_tol: float
    float_tol: float
    select_cutoff: float
    ci_coeff_cutoff: float
    def __init__(self) -> None: ...
