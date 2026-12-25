# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.mcscf.newton_casscf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.mcscf import mc1step as mc1step
from pyscf.mcscf import newton_casscf as newton_casscf
from pyscf.mcscf import casci_symm as casci_symm
from pyscf import fci as fci

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _symmetrize(mat: Incomplete, orbsym: _ArrayLike, groupname: Incomplete) -> _Array: ...

class CASSCF(pyscf.mcscf.newton_casscf.CASSCF):
    fcisolver: Incomplete
    converged: Incomplete
    def __init__(self, mf_or_mol: Incomplete, ncas: int = ..., nelecas: int | Sequence[int] = ..., ncore: int | Sequence[int] | None = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., ci0: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., _kern: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, Incomplete]: ...
    def uniq_var_indices(self, nmo: int | Sequence[int], ncore: int | Sequence[int], ncas: int, frozen: int | Sequence[Any] | _Array) -> _Array: ...
    def _eig(self, mat: Incomplete, b0: Incomplete, b1: Incomplete, orbsym: _ArrayLike | None = ...) -> tuple[_Array, _Array]: ...
    def rotate_mo(self, mo: Incomplete, u: Incomplete, log: pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def cas_natorb(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., sort: bool = ..., casdm1: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_meta_lowdin: Incomplete = ...) -> tuple[Incomplete, Incomplete, _Array]: ...
    def cas_natorb_(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., sort: bool = ..., casdm1: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_meta_lowdin: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
