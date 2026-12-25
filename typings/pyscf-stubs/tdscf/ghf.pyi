# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.scf.hf
import pyscf.tdscf.rhf

from pyscf import lib as lib
from pyscf import scf as scf
from pyscf import ao2mo as ao2mo
from pyscf import symm as symm
from pyscf.lib import logger as logger
from pyscf.tdscf import rhf as rhf
from pyscf.tdscf._lr_eig import eigh as _eigh_lr_eigh
from pyscf.tdscf._lr_eig import eig as _eig_lr_eig
from pyscf.scf import ghf_symm as ghf_symm
from pyscf.data import nist as nist

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

lr_eigh = _eigh_lr_eigh
lr_eig = _eig_lr_eig
OUTPUT_THRESHOLD: float
MO_BASE: int
REAL_EIG_THRESHOLD: float
def gen_tda_operation(mf: pyscf.scf.hf.SCF, fock_ao: _ArrayLike | None = ..., wfnsym: int | str | None = ..., with_nlc: bool = ...) -> tuple[Incomplete, Incomplete]: ...
gen_tda_hop = gen_tda_operation
def _gen_tda_operation(td: pyscf.tdscf.rhf.TDBase, fock_ao: _ArrayLike | None = ..., wfnsym: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
def _get_x_sym_table(td: pyscf.tdscf.rhf.TDBase) -> Incomplete: ...
def get_ab(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
def get_nto(tdobj: pyscf.tdscf.rhf.TDBase, state: int = ..., threshold: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, _Array]: ...
def analyze(tdobj: pyscf.tdscf.rhf.TDBase, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
def _contract_multipole(tdobj: pyscf.tdscf.rhf.TDBase, ints: Incomplete, hermi: int = ..., xy: Incomplete = ...) -> _Array: ...
def gen_tdhf_operation(mf: pyscf.scf.hf.SCF, fock_ao: _ArrayLike | None = ..., wfnsym: Incomplete = ..., with_nlc: bool = ...) -> tuple[Incomplete, Incomplete]: ...
def _gen_tdhf_operation(td: pyscf.tdscf.rhf.TDBase, fock_ao: _ArrayLike | None = ..., wfnsym: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...

class TDBase(pyscf.tdscf.rhf.TDBase):
    xy: list[Any]
    def get_ab(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def analyze(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def get_nto(self, state: int = ..., threshold: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, _Array]: ...
    def _contract_multipole(self, ints: Incomplete, hermi: int = ..., xy: Incomplete = ...) -> _Array: ...
    def kernel(self, *args: Any, **kwargs: Any) -> tuple[Incomplete, list[Any]] | Any: ...

class TDA(TDBase):
    singlet: Incomplete
    xy: list[Any]
    converged: Incomplete
    e: Incomplete
    nstates: Incomplete
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, nstates: int | None = ..., wfnsym: Incomplete = ..., return_symmetry: bool = ...) -> Incomplete: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[Incomplete, list[Any]]: ...

class TDHF(TDBase):
    singlet: Incomplete
    xy: list[Any]
    e: Incomplete
    converged: Incomplete
    nstates: Incomplete
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, nstates: int | None = ..., wfnsym: Incomplete = ..., return_symmetry: bool = ...) -> Incomplete: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[Incomplete, list[Any]]: ...
CIS = TDA
RPA = TDHF
TDGHF = TDHF
