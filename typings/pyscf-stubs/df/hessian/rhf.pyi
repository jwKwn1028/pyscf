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
from pyscf import ao2mo as ao2mo
from pyscf.hessian import rhf as _rhf_rhf_hess
from pyscf.df.grad.rhf import _int3c_wrapper as _int3c_wrapper
from pyscf.df.grad.rhf import _gen_metric_solver as _gen_metric_solver
from pyscf.df.grad.rhf import _make_auxmol as _make_auxmol
from pyscf.df.incore import LINEAR_DEP_THR as _LINEAR_DEP_THR_LINEAR_DEP_THRESHOLD

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_hess = _rhf_rhf_hess
LINEAR_DEP_THRESHOLD = _LINEAR_DEP_THR_LINEAR_DEP_THRESHOLD
def _pinv(a: Incomplete, lindep: float = ...) -> _Array: ...
def partial_hess_elec(hessobj: pyscf.hessian.rhf.HessianBase, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
def _partial_hess_ejk(hessobj: pyscf.hessian.rhf.HessianBase, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_k: bool = ...) -> tuple[_Array, _Array, _Array]: ...
def make_h1(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, chkfile: str | bool | None = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
def _gen_jk(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, chkfile: str | bool | None = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., with_k: bool = ...) -> Incomplete: ...
def _load_dim0(dat: Incomplete, p0: Incomplete, p1: Incomplete) -> _Array: ...

class Hessian(pyscf.hessian.rhf.Hessian):
    auxbasis_response: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def partial_hess_elec(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
    def make_h1(self, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, chkfile: str | bool | None = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
