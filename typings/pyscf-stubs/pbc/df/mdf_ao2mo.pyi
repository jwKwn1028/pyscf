# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.ao2mo.incore import _conc_mos as _conc_mos
from pyscf.pbc.df.fft_ao2mo import _format_kpts as _format_kpts
from pyscf.pbc.df.fft_ao2mo import _iskconserv as _iskconserv
from pyscf.pbc.df import df_ao2mo as df_ao2mo
from pyscf.pbc.df import aft_ao2mo as aft_ao2mo
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.pbc.lib.kpts_helper import unique as unique

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

gamma_point = _is_zero_gamma_point
def get_eri(mydf: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., compact: Incomplete = ...) -> _Array: ...
def general(mydf: Incomplete, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., compact: Incomplete = ...) -> _Array: ...
def ao2mo_7d(mydf: Incomplete, mo_coeff_kpts: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., factor: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
