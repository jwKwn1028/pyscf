# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.hessian.rhf
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.grad import rks as _rks_rks_grad
from pyscf.hessian import rhf as _rhf_rhf_hess
from pyscf.hessian import uhf as _uhf_uhf_hess
from pyscf.hessian import rks as _rks_rks_hess
from pyscf.dft import numint as numint
from pyscf.hessian.rhf import _get_jk as _get_jk
from pyscf import dft as dft

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
rhf_hess = _rhf_rhf_hess
uhf_hess = _uhf_uhf_hess
rks_hess = _rks_rks_hess
def partial_hess_elec(hessobj: pyscf.hessian.rhf.HessianBase, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
def make_h1(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, chkfile: str | bool | None = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, _Array]: ...
XX: int
XY: int
XZ: int
YX: int
YY: int
YZ: int
ZX: int
ZY: int
ZZ: int
XXX: int
XXY: int
XXZ: int
XYY: int
XYZ: int
XZZ: int
YYY: int
YYZ: int
YZZ: int
ZZZ: int
def _get_vxc_diag(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, max_memory: float) -> tuple[Incomplete, Incomplete]: ...
def _get_vxc_deriv2(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, max_memory: float) -> tuple[_Array, _Array]: ...
def _get_exc_deriv2(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, atmlst: Sequence[int] | _Array, max_memory: float) -> _Array: ...
def _get_vxc_deriv1(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, max_memory: float) -> tuple[_Array, _Array]: ...

class Hessian(pyscf.hessian.rhf.HessianBase):
    grid_response: Incomplete
    grids: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def hess_elec(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo1: Incomplete = ..., mo_e1: Incomplete = ..., h1ao: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def gen_hop(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, _Array]: ...
    def solve_mo1(self, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, h1ao: Incomplete, fx: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[tuple[Incomplete, Incomplete], tuple[Incomplete, Incomplete]]: ...
    def partial_hess_elec(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def make_h1(self, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, chkfile: str | bool | None = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, _Array]: ...
