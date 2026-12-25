# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.grad.ccsd
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf import df as df
from pyscf.lib import logger as logger
from pyscf.cc import ccsd_rdm as ccsd_rdm
from pyscf.ao2mo.outcore import balance_partition as balance_partition
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad import ccsd as _ccsd_ccsd_grad
from pyscf.grad.mp2 import _index_frozen_active as _index_frozen_active
from pyscf.grad.mp2 import has_frozen_orbitals as has_frozen_orbitals
from pyscf.df.grad.rhf import _int3c_wrapper as _int3c_wrapper
from pyscf.df.grad.rhf import _gen_metric_solver as _gen_metric_solver
from pyscf.cc import dfccsd as dfccsd

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
ccsd_grad = _ccsd_ccsd_grad
def _auxmol(mycc: pyscf.cc.ccsd.CCSDBase) -> tuple[Incomplete, Incomplete]: ...
def _pair_weights(nao: int) -> _Array: ...
def solve_df_rdm2(cc_grad: Incomplete, fdm2: Incomplete, max_memory: float | None = ...) -> tuple[_Array, Incomplete, _Array]: ...
def _contract_dfdm2(cc_grad: Incomplete, fdm2: Incomplete, atmlst: Sequence[int] | _Array, max_memory: float | None = ...) -> tuple[_Array, _Array]: ...
def grad_elec(cc_grad: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., d1: Incomplete = ..., d2: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...

class Gradients(pyscf.grad.ccsd.Gradients):
    auxbasis_response: Incomplete
    with_df: Incomplete
    def __init__(self, mycc: pyscf.cc.ccsd.CCSDBase) -> None: ...
    def check_sanity(self) -> None: ...
    def grad_elec(self, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., l1: _ArrayLike | None = ..., l2: _ArrayLike | None = ..., eris: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., d1: Incomplete = ..., d2: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
