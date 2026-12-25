# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.scf.hf
import pyscf.soscf.newton_ah

from pyscf import lib as lib
from pyscf.scf import hf as hf
from pyscf.x2c import x2c as x2c
from pyscf.x2c import _response_functions as _response_functions
from pyscf.soscf import newton_ah as newton_ah
from pyscf.soscf.newton_ah import gen_g_hop_dhf as _gen_g_hop_dhf_gen_g_hop_x2chf

_ArrayLike: TypeAlias = ArrayLike

gen_g_hop_x2chf = _gen_g_hop_dhf_gen_g_hop_x2chf
def newton(mf: pyscf.scf.hf.SCF) -> pyscf.scf.hf.SCF: ...

class SecondOrderX2CRHF(pyscf.soscf.newton_ah._CIAH_SOSCF):
    def update_rotate_matrix(self, dx: Incomplete, mo_occ: _ArrayLike, u0: Incomplete = ..., mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def rotate_mo(self, mo_coeff: _ArrayLike, u: Incomplete, log: pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def gen_g_hop(self, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, fock_ao: _ArrayLike | None = ..., h1e: _ArrayLike | None = ..., with_symmetry: bool = ..., with_nlc: bool = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...

class SecondOrderX2CUHF(pyscf.soscf.newton_ah._CIAH_SOSCF):
    def update_rotate_matrix(self, dx: Incomplete, mo_occ: _ArrayLike, u0: Incomplete = ..., mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def rotate_mo(self, mo_coeff: _ArrayLike, u: Incomplete, log: pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def gen_g_hop(self, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, fock_ao: _ArrayLike | None = ..., h1e: _ArrayLike | None = ..., with_symmetry: bool = ..., with_nlc: bool = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
