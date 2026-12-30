# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.lib import logger as logger
from pyscf.lib.misc import current_memory as current_memory
from pyscf.lib.numpy_helper import tag_array as tag_array
from pyscf.gto.eval_gto import BLKSIZE as BLKSIZE
from pyscf.mcpdft.otpd import get_ontop_pair_density as get_ontop_pair_density
from pyscf.mcpdft.pdft_eff import _ERIS as _ERIS

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(ot: Incomplete, dm1s: _ArrayLike, cascm2: _ArrayLike, mo_coeff: _ArrayLike, ncore: int, ncas: int, max_memory: float = ..., hermi: int = ..., paaa_only: bool = ..., aaaa_only: bool = ..., jk_pc: bool = ...) -> tuple[Incomplete, _Array, Incomplete]: ...
def lazy_kernel(ot: Incomplete, dm1s: _ArrayLike, cascm2: _ArrayLike, mo_cas: _ArrayLike, max_memory: float = ..., hermi: int = ..., veff2_mo: Incomplete = ...) -> tuple[_Array, _Array]: ...
def get_veff_1body(otfnal: Incomplete, rho: _ArrayLike, Pi: _ArrayLike, ao: Incomplete, weight: _ArrayLike, kern: _ArrayLike | None = ..., non0tab: _ArrayLike | None = ..., shls_slice: Sequence[int] | None = ..., ao_loc: _ArrayLike | None = ..., hermi: int = ..., **kwargs: Any) -> Incomplete: ...
def get_veff_2body(otfnal: Incomplete, rho: _ArrayLike, Pi: _ArrayLike, ao: _ArrayLike, weight: _ArrayLike, aosym: int | str = ..., kern: _ArrayLike | None = ..., vao: _ArrayLike | None = ..., **kwargs: Any) -> Incomplete: ...
def get_veff_2body_kl(otfnal: Incomplete, rho: _ArrayLike, Pi: _ArrayLike, ao_k: _ArrayLike, ao_l: _ArrayLike, weight: _ArrayLike, symm: bool = ..., kern: _ArrayLike | None = ..., **kwargs: Any) -> Incomplete: ...
