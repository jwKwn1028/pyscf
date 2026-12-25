# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf import ao2mo as ao2mo
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.ao2mo.incore import iden_coeffs as iden_coeffs
from pyscf.ao2mo.incore import _conc_mos as _conc_mos
from pyscf.lib.numpy_helper import zdotNN as zdotNN
from pyscf.lib.numpy_helper import zdotNC as zdotNC
from pyscf.pbc.df.fft_ao2mo import _format_kpts as _format_kpts
from pyscf.pbc.df.fft_ao2mo import _iskconserv as _iskconserv
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.pbc.lib.kpts_helper import unique as unique

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

gamma_point = _is_zero_gamma_point
def get_eri(mydf: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., compact: Incomplete = ...) -> _Array: ...
def general(mydf: Incomplete, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., compact: Incomplete = ...) -> _Array: ...
def ao2mo_7d(mydf: Incomplete, mo_coeff_kpts: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., factor: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def _mo_as_complex(mo_coeffs: Incomplete) -> list[Any]: ...
def _dtrans(Lpq: Incomplete, Lij: Incomplete, ijmosym: Incomplete, moij: Incomplete, ijslice: Incomplete, Lrs: Incomplete, Lkl: Incomplete, klmosym: Incomplete, mokl: Incomplete, klslice: Incomplete, sym: Incomplete) -> tuple[_Array, _Array]: ...
def _ztrans(Lpq: Incomplete, zij: Incomplete, moij: Incomplete, ijslice: Incomplete, Lrs: Incomplete, zkl: Incomplete, mokl: Incomplete, klslice: Incomplete, sym: Incomplete) -> tuple[_Array, _Array]: ...
def warn_pbc2d_eri(mydf: Incomplete) -> None: ...

class PBC2DIntegralsWarning(Incomplete):
    ...
