# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc import tools as tools
from pyscf.pbc.df.df_jk import _format_dms as _format_dms
from pyscf.pbc.df.df_jk import _format_kpts_band as _format_kpts_band
from pyscf.pbc.df.df_jk import _format_jks as _format_jks
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.tools.k2gamma import kpts_to_kmesh as kpts_to_kmesh

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_j_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def get_j_e1_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def get_k_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., exxdiv: str | None = ...) -> _Array: ...
def get_k_e1_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., exxdiv: Incomplete = ...) -> _Array: ...
def get_jk(mydf: Incomplete, dm: _ArrayLike, hermi: int = ..., kpt: _ArrayLike = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., with_j: bool = ..., with_k: bool = ..., exxdiv: str | None = ...) -> tuple[_Array | Any, _Array | Any]: ...
def get_j(mydf: Incomplete, dm: _ArrayLike, hermi: int = ..., kpt: _ArrayLike = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def get_k(mydf: Incomplete, dm: _ArrayLike, hermi: int = ..., kpt: _ArrayLike = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., exxdiv: str | None = ...) -> _Array: ...
