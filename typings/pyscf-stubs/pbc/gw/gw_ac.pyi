# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gw.gw_ac
import pyscf.scf.hf

from pyscf.ao2mo._ao2mo import nr_e2 as nr_e2
from pyscf.lib.misc import current_memory as current_memory
from pyscf.lib import logger as logger
from pyscf.pbc import df as df
from pyscf.pbc import scf as scf
from pyscf.pbc.df.fft_ao2mo import _format_kpts as _format_kpts
from pyscf.pbc.df.df_ao2mo import warn_pbc2d_eri as warn_pbc2d_eri
from pyscf.gw.gw_ac import GWAC as _GWAC_GWAC_mol

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

GWAC_mol = _GWAC_GWAC_mol

class GWAC(pyscf.gw.gw_ac.GWAC):
    fc: Incomplete
    with_df: Incomplete
    _keys: set[Any]
    mo_energy: _Array
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., auxbasis: Incomplete = ...) -> None: ...
    def dump_flags(self) -> None: ...
    def initialize_df(self, auxbasis: str | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def loop_ao2mo(self, mo_coeff: _ArrayLike | None = ..., ijslice: Incomplete = ...) -> Incomplete: ...
    def get_sigma_exchange(self, mo_coeff: _ArrayLike) -> Incomplete: ...
