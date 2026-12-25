# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.hessian.rhf
import pyscf.hessian.rks
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.hessian import rks as _rks_rks_hess
from pyscf.df.hessian import rhf as _rhf_df_rhf_hess

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_hess = _rks_rks_hess
df_rhf_hess = _rhf_df_rhf_hess
def partial_hess_elec(hessobj: pyscf.hessian.rhf.HessianBase, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
def make_h1(hessobj: pyscf.hessian.rhf.HessianBase, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, chkfile: str | bool | None = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...

class Hessian(pyscf.hessian.rks.Hessian):
    auxbasis_response: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def partial_hess_elec(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def make_h1(self, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, chkfile: str | bool | None = ..., atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
