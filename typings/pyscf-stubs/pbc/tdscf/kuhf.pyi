# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.tdscf.krhf
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.tdscf import uhf as uhf
from pyscf.tdscf._lr_eig import eigh as _eigh_lr_eigh
from pyscf.tdscf._lr_eig import eig as _eig_lr_eig
from pyscf.pbc import scf as scf
from pyscf.pbc.tdscf.krhf import KTDBase as KTDBase
from pyscf.pbc.tdscf.krhf import _get_e_ia as _get_e_ia
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_is_gamma_point
from pyscf.pbc.lib.kpts_helper import get_kconserv_ria as get_kconserv_ria
from pyscf.pbc.lib.kpts_helper import conj_mapping as conj_mapping
from pyscf.pbc.scf import _response_functions as _response_functions

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

lr_eigh = _eigh_lr_eigh
lr_eig = _eig_lr_eig
is_gamma_point = _is_zero_is_gamma_point
REAL_EIG_THRESHOLD: float
def get_ab(mf: pyscf.scf.hf.SCF, kshift: int = ...) -> tuple[tuple[_Array, _Array, _Array], tuple[_Array, _Array, _Array]]: ...
def _unpack(vo: Incomplete, mo_occ: _ArrayLike, kconserv: _ArrayLike) -> tuple[list[Any], list[Any]]: ...

class TDA(pyscf.pbc.tdscf.krhf.KTDBase):
    xy: list[Any]
    e: list[Any]
    converged: list[Any]
    def get_ab(self, mf: pyscf.scf.hf.SCF | None = ..., kshift: int = ...) -> tuple[tuple[_Array, _Array, _Array], tuple[_Array, _Array, _Array]]: ...
    def gen_vind(self, mf: pyscf.scf.hf.SCF, kshift: int = ...) -> tuple[Incomplete, _Array]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, kshift: int, nstates: int | None = ...) -> _Array: ...
    def kernel(self, x0: Incomplete = ...) -> tuple[list[Any], list[Any]] | Any: ...

class TDHF(pyscf.pbc.tdscf.krhf.KTDBase):
    xy: list[Any]
    e: list[Any]
    converged: list[Any]
    def gen_vind(self, mf: pyscf.scf.hf.SCF, kshift: int = ...) -> tuple[Incomplete, _Array]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, kshift: int, nstates: int | None = ..., wfnsym: Incomplete = ...) -> _Array: ...
    def kernel(self, x0: Incomplete = ...) -> tuple[list[Any], list[Any]] | Any: ...
    def get_ab(self, mf: pyscf.scf.hf.SCF | None = ..., kshift: int = ...) -> tuple[tuple[_Array, _Array, _Array], tuple[_Array, _Array, _Array]]: ...
CIS = TDA
KTDA = TDA
RPA = TDHF
KTDHF = TDHF
