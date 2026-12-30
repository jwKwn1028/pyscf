# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.lib import logger as logger
from pyscf.lib.numpy_helper import tag_array as tag_array
from pyscf.lib.misc import current_memory as current_memory
from pyscf.gto.eval_gto import BLKSIZE as BLKSIZE
from pyscf.mcpdft.otpd import get_ontop_pair_density as get_ontop_pair_density
from pyscf.mcpdft.pdft_eff import _ERIS as _ERIS
from pyscf.mcpdft.tfnal_derivs import contract_fot as contract_fot

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(ot: Incomplete, dm1s: _ArrayLike, cascm2: _ArrayLike, c_dm1s: _ArrayLike, c_cascm2: _ArrayLike, mo_coeff: _ArrayLike, ncore: int, ncas: int, max_memory: float = ..., hermi: int = ..., paaa_only: bool = ..., aaaa_only: bool = ..., jk_pc: bool = ..., delta: bool = ...) -> tuple[_Array, Incomplete]: ...
def lazy_kernel(ot: Incomplete, dm1s: Incomplete, cascm2: Incomplete, c_dm1s: Incomplete, c_cascm2: Incomplete, mo_cas: Incomplete, hermi: int = ..., max_memory: float = ..., delta: bool = ...) -> tuple[_Array, _Array]: ...
def get_feff_1body(otfnal: Incomplete, rho: _ArrayLike, Pi: _ArrayLike, crho: _ArrayLike, cPi: _ArrayLike, ao: Incomplete, weight: _ArrayLike, kern: _ArrayLike | None = ..., non0tab: _ArrayLike | None = ..., shls_slice: Sequence[int] | None = ..., ao_loc: _ArrayLike | None = ..., hermi: int = ..., **kwargs: Any) -> Incomplete: ...
def get_feff_2body(otfnal: Incomplete, rho: _ArrayLike, Pi: _ArrayLike, crho: _ArrayLike, cPi: _ArrayLike, ao: _ArrayLike, weight: _ArrayLike, aosym: int | str = ..., kern: _ArrayLike | None = ..., fao: _ArrayLike | None = ..., **kwargs: Any) -> Incomplete: ...
def get_feff_2body_kl(otfnal: Incomplete, rho: _ArrayLike, Pi: _ArrayLike, crho: _ArrayLike, cPi: _ArrayLike, ao_k: _ArrayLike, ao_l: _ArrayLike, weight: _ArrayLike, symm: bool = ..., kern: _ArrayLike | None = ..., **kwargs: Any) -> Incomplete: ...
