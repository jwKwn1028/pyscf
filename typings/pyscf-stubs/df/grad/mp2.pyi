# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.mp2
import pyscf.grad.rhf
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf import df as df
from pyscf.lib import logger as logger
from pyscf.mp import mp2 as mp2
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.ao2mo.outcore import balance_partition as balance_partition
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad import mp2 as _mp2_mp2_grad
from pyscf.grad.mp2 import _index_frozen_active as _index_frozen_active
from pyscf.grad.mp2 import has_frozen_orbitals as has_frozen_orbitals
from pyscf.df.grad.rhf import _int3c_wrapper as _int3c_wrapper
from pyscf.df.grad.rhf import _gen_metric_solver as _gen_metric_solver
from pyscf.df.grad.ccsd import _auxmol as _auxmol
from pyscf.df.grad.ccsd import _pair_weights as _pair_weights

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
mp2_grad = _mp2_mp2_grad
def make_df_rdm2(mp_grad: Incomplete, t2: _ArrayLike, orbo: Incomplete, orbv: Incomplete, max_memory: float | None = ...) -> tuple[_Array, _Array]: ...
def _contract_dfdm2(mp_grad: Incomplete, dfdm2: Incomplete, metric: Incomplete, orbo: Incomplete, orbv: Incomplete, atmlst: Sequence[int] | _Array, max_memory: float | None = ...) -> tuple[_Array, _Array]: ...
def _contract_vhf1(mp_grad: Incomplete, mf_grad: pyscf.grad.rhf.GradientsBase, hf_dm1: _ArrayLike, dm1p: _ArrayLike, atmlst: Sequence[int] | _Array) -> _Array: ...
def _contract_dfvhf1(mp_grad: Incomplete, hf_dm1: _ArrayLike, dm1p: _ArrayLike, atmlst: Sequence[int] | _Array, max_memory: float | None = ...) -> _Array: ...
def grad_elec(mp_grad: Incomplete, t2: _ArrayLike, atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...

class Gradients(pyscf.grad.mp2.Gradients):
    auxbasis_response: Incomplete
    def grad_elec(self, t2: _ArrayLike, atmlst: Sequence[int] | _Array | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
Grad = Gradients
