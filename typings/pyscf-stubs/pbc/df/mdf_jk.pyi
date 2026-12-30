# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf.pbc.df import df_jk as df_jk
from pyscf.pbc.df import aft_jk as aft_jk

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def density_fit(mf: pyscf.scf.hf.SCF, auxbasis: Incomplete = ..., mesh: Incomplete = ..., with_df: Incomplete = ...) -> pyscf.scf.hf.SCF: ...
def get_j_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def get_k_kpts(mydf: Incomplete, dm_kpts: _ArrayLike, hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., exxdiv: Incomplete = ...) -> _Array: ...
def get_jk(mydf: Incomplete, dm: _ArrayLike, hermi: int = ..., kpt: _ArrayLike = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., with_j: bool = ..., with_k: bool = ..., exxdiv: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
