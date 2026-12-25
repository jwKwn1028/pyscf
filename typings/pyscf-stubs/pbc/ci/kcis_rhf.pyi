# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.pbc.lib.kpts_helper
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc import scf as scf
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.pbc.mp.kmp2 import get_nocc as get_nocc
from pyscf.pbc.mp.kmp2 import get_nmo as get_nmo
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx
from pyscf.pbc.mp.kmp2 import padded_mo_coeff as padded_mo_coeff
from pyscf.pbc.mp.kmp2 import get_frozen_mask as get_frozen_mask
from pyscf.pbc.df import df as df
from pyscf.pbc import tools as tools
from pyscf.pbc.cc.ccsd import _adjust_occ as _adjust_occ
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib.numpy_helper import direct_sum as direct_sum

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(cis: Incomplete, nroots: int = ..., eris: Incomplete = ..., kptlist: Incomplete = ..., **kargs: Any) -> tuple[Incomplete, Incomplete]: ...
def cis_matvec_singlet(cis: Incomplete, vector: _ArrayLike, kshift: int, eris: Incomplete = ...) -> Incomplete: ...
def cis_H(cis: Incomplete, kshift: int, eris: Incomplete = ...) -> _Array: ...
def cis_diag(cis: Incomplete, kshift: int, eris: Incomplete = ...) -> _Array: ...
def _init_cis_df_eris(cis: Incomplete, eris: Incomplete) -> Incomplete: ...

class KCIS(pyscf.lib.misc.StreamObject):
    ovov: Incomplete
    voov: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    frozen: Incomplete
    mo_occ: Incomplete
    mo_coeff: Incomplete
    khelper: pyscf.pbc.lib.kpts_helper.KptsHelper
    davidson: Incomplete
    build_full_H: Incomplete
    direct: Incomplete
    keep_exxdiv: Incomplete
    conv_tol: float
    max_cycle: Incomplete
    max_space: Incomplete
    max_memory: Incomplete
    kpts: Incomplete
    _scf: pyscf.scf.hf.SCF
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    @property
    def nkpts(self) -> int: ...
    @property
    def nocc(self) -> Incomplete: ...
    @property
    def nmo(self) -> Incomplete: ...
    def vector_size(self) -> _Array: ...
    def vector_to_amplitudes(self, vector: _ArrayLike, nkpts: int | None = ..., nmo: int | Sequence[int] | None = ..., nocc: int | Sequence[int] | None = ...) -> Incomplete: ...
    def amplitudes_to_vector(self, r: Incomplete) -> Incomplete: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def gen_matvec(self, kshift: int, eris: Incomplete = ..., **kwargs: Any) -> tuple[Incomplete, _Array]: ...
    def get_init_guess(self, nroots: int = ..., diag: _ArrayLike | None = ...) -> list[Any]: ...
    def get_kconserv_r(self, kshift: int) -> _Array: ...
    def get_nocc(self, per_kpoint: bool = ...) -> Incomplete: ...
    def get_nmo(self, per_kpoint: bool = ...) -> Incomplete: ...
    def get_frozen_mask(self) -> list[Any]: ...
    def get_diag(self, kshift: int, eris: Incomplete = ...) -> _Array: ...
    def matvec(self, vector: _ArrayLike, kshift: int, eris: Incomplete = ...) -> Incomplete: ...
    def kernel(self, nroots: int = ..., eris: Incomplete = ..., kptlist: Incomplete = ..., **kargs: Any) -> tuple[Incomplete, Incomplete]: ...

class _CIS_ERIS:
    dtype: Incomplete
    voov: Incomplete
    ovov: Incomplete
    feri1: pyscf.lib.misc.H5TmpFile
    mo_energy: list[Any]
    fock: _Array
    mo_coeff: _Array
    def __init__(self, cis: Incomplete, mo_coeff: _ArrayLike | None = ..., method: str = ...) -> None: ...
