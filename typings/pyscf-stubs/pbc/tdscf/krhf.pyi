# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.pbc.tdscf.rhf
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import linalg_helper as linalg_helper
from pyscf.lib import logger as logger
from pyscf.tdscf import rhf as rhf
from pyscf.tdscf._lr_eig import eigh as _eigh_lr_eigh
from pyscf.tdscf._lr_eig import eig as _eig_lr_eig
from pyscf.pbc import scf as scf
from pyscf.pbc.tdscf.rhf import TDBase as TDBase
from pyscf.pbc.scf import _response_functions as _response_functions
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_is_gamma_point
from pyscf.pbc.lib.kpts_helper import get_kconserv_ria as get_kconserv_ria
from pyscf.pbc.lib.kpts_helper import conj_mapping as conj_mapping
from pyscf.pbc.df.df_ao2mo import warn_pbc2d_eri as warn_pbc2d_eri
from pyscf.pbc import df as _df_pbcdf
from pyscf.data import nist as nist

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

lr_eigh = _eigh_lr_eigh
lr_eig = _eig_lr_eig
is_gamma_point = _is_zero_is_gamma_point
pbcdf = _df_pbcdf
REAL_EIG_THRESHOLD: float
def get_ab(mf: pyscf.scf.hf.SCF, kshift: int = ...) -> tuple[_Array, _Array]: ...
def _get_e_ia(mo_energy: _ArrayLike, mo_occ: _ArrayLike, kconserv: _ArrayLike | None = ...) -> Incomplete: ...
def _unpack(vo: Incomplete, mo_occ: _ArrayLike, kconserv: _ArrayLike) -> list[Any]: ...

class KTDBase(pyscf.pbc.tdscf.rhf.TDBase):
    kshift_lst: Incomplete
    xy: list[Any]
    e: list[Any]
    converged: list[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, kshift_lst: Incomplete = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    def check_sanity(self) -> None: ...
    def _finalize(self) -> Self: ...
    def get_nto(self, *args: Any, **kwargs: Any) -> Incomplete: ...

class TDA(KTDBase):
    xy: list[Any]
    e: list[Any]
    converged: list[Any]
    def get_ab(self, mf: pyscf.scf.hf.SCF | None = ..., kshift: int = ...) -> tuple[_Array, _Array]: ...
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ..., kshift: int = ...) -> tuple[Incomplete, _Array]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, kshift: int, nstates: int | None = ...) -> _Array: ...
    def kernel(self, x0: Incomplete = ...) -> Incomplete: ...

class TDHF(KTDBase):
    xy: list[Any]
    e: list[Any]
    converged: list[Any]
    def gen_vind(self, mf: pyscf.scf.hf.SCF, kshift: int = ...) -> tuple[Incomplete, _Array]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, kshift: int, nstates: int | None = ...) -> _Array: ...
    def kernel(self, x0: Incomplete = ...) -> Incomplete: ...
    def get_ab(self, mf: pyscf.scf.hf.SCF | None = ..., kshift: int = ...) -> tuple[_Array, _Array]: ...
CIS = TDA
KTDA = TDA
RPA = TDHF
KTDHF = TDHF
