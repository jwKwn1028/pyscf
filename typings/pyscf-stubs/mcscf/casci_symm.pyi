# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.mcscf.casci

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import scf as scf
from pyscf import symm as symm
from pyscf import fci as fci
from pyscf.mcscf import casci as casci
from pyscf.mcscf import addons as addons
from pyscf.scf.hf_symm import map_degeneracy as map_degeneracy

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def eig(mat: Incomplete, orbsym: _ArrayLike) -> tuple[_Array, _Array]: ...
def label_symmetry_(mc: pyscf.mcscf.casci.CASBase, mo_coeff: _ArrayLike, ci0: _ArrayLike | None = ...) -> _Array: ...

class SymAdaptedCASCI(pyscf.mcscf.casci.CASCI):
    fcisolver: Incomplete
    def __init__(self, mf_or_mol: Incomplete, ncas: int = ..., nelecas: int | Sequence[int] = ..., ncore: int | Sequence[int] | None = ...) -> None: ...
    @property
    def wfnsym(self) -> None: ...
    @wfnsym.setter
    def wfnsym(self, value: Incomplete) -> None: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., ci0: _ArrayLike | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def _eig(self, mat: Incomplete, b0: Incomplete, b1: Incomplete, orbsym: _ArrayLike | None = ...) -> tuple[_Array, _Array]: ...
    def sort_mo_by_irrep(self, cas_irrep_nocc: Incomplete, cas_irrep_ncore: Incomplete = ..., mo_coeff: _ArrayLike | None = ..., s: Incomplete = ...) -> Incomplete: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
    def cas_natorb(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., sort: bool = ..., casdm1: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_meta_lowdin: Incomplete = ...) -> tuple[Incomplete, Incomplete, _Array]: ...
    def cas_natorb_(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., sort: bool = ..., casdm1: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_meta_lowdin: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
CASCI = SymAdaptedCASCI
