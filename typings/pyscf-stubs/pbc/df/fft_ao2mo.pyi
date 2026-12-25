# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf import ao2mo as ao2mo
from pyscf.ao2mo.incore import iden_coeffs as iden_coeffs
from pyscf.pbc import tools as tools
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.pbc.lib.kpts_helper import unique as unique

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

gamma_point = _is_zero_gamma_point
def get_eri(mydf: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., compact: Incomplete = ...) -> _Array: ...
def general(mydf: Incomplete, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., compact: Incomplete = ...) -> _Array: ...
def _contract_compact(mydf: Incomplete, mos: Incomplete, coulG: Incomplete, max_memory: float) -> _Array: ...
def _contract_plain(mydf: Incomplete, mos: Incomplete, coulG: Incomplete, phase: Incomplete, max_memory: float) -> _Array: ...
def get_ao_pairs_G(mydf: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., q: Incomplete = ..., shls_slice: Sequence[int] | None = ..., compact: Incomplete = ...) -> Incomplete: ...
def get_mo_pairs_G(mydf: Incomplete, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., q: Incomplete = ..., compact: Incomplete = ...) -> Incomplete: ...
def ao2mo_7d(mydf: Incomplete, mo_coeff_kpts: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., factor: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def _format_kpts(kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> _Array: ...
def _iskconserv(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> bool: ...
