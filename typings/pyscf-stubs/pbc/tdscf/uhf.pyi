# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.tdscf.rhf
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.tdscf import uhf as uhf
from pyscf.pbc.tdscf import rhf as _rhf_td_rhf
from pyscf.pbc.tdscf.rhf import TDBase as TDBase
from pyscf.pbc import scf as scf

_Array: TypeAlias = NDArray[Any]

td_rhf = _rhf_td_rhf
def get_ab(mf: pyscf.scf.hf.SCF) -> tuple[tuple[_Array, _Array, _Array], tuple[_Array, _Array, _Array]]: ...

class TDA(pyscf.pbc.tdscf.rhf.TDBase):
    singlet: Incomplete
    def get_ab(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[tuple[_Array, _Array, _Array], tuple[_Array, _Array, _Array]]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, nstates: int | None = ..., wfnsym: Incomplete = ..., return_symmetry: bool = ...) -> Incomplete: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[Incomplete, list[Any]]: ...
    def _gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, _Array]: ...
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...

class TDHF(pyscf.pbc.tdscf.rhf.TDBase):
    singlet: Incomplete
    def get_ab(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[tuple[_Array, _Array, _Array], tuple[_Array, _Array, _Array]]: ...
    def get_init_guess(self, mf: pyscf.scf.hf.SCF, nstates: int | None = ..., wfnsym: Incomplete = ..., return_symmetry: bool = ...) -> Incomplete: ...
    def kernel(self, x0: Incomplete = ..., nstates: int | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def _gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, _Array]: ...
    def gen_vind(self, mf: pyscf.scf.hf.SCF | None = ...) -> tuple[Incomplete, Incomplete]: ...
CIS = TDA
RPA = TDHF
TDUHF = TDHF
