# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.pbc.gw.krpa

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.ao2mo.incore import _conc_mos as _conc_mos
from pyscf.pbc import scf as scf
from pyscf.pbc import tools as tools
from pyscf.pbc.mp.kump2 import get_nocc as get_nocc
from pyscf.pbc.mp.kump2 import get_nmo as get_nmo
from pyscf.pbc.mp.kump2 import get_frozen_mask as get_frozen_mask
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.pbc.gw.kugw_ac import get_rho_response as get_rho_response
from pyscf.pbc.gw.kugw_ac import get_rho_response_metal as get_rho_response_metal
from pyscf.pbc.gw.kugw_ac import get_rho_response_head as get_rho_response_head
from pyscf.pbc.gw.kugw_ac import get_rho_response_wing as get_rho_response_wing
from pyscf.pbc.gw.kugw_ac import get_qij as get_qij
from pyscf.pbc.gw.krpa import KRPA as KRPA
from pyscf.pbc.gw.krpa import rho_accum_inner as rho_accum_inner
from pyscf.pbc.gw.krpa import rho_wing_accum_inner as rho_wing_accum_inner
from pyscf.pbc.gw.krpa import get_rpa_ecorr_w as get_rpa_ecorr_w
from pyscf.pbc.gw.krpa import get_kconserv_ria_efficient as get_kconserv_ria_efficient

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(rpa: Incomplete, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, nw: int | None = ..., with_e_hf: float | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def get_idx_metal(mo_occ: _ArrayLike, threshold: float = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def get_rpa_ecorr(rpa: Incomplete, freqs: _ArrayLike, wts: _ArrayLike) -> Incomplete: ...
def get_rpa_ecorr_outcore(rpa: Incomplete, freqs: _ArrayLike, wts: _ArrayLike) -> Incomplete: ...
def get_rpa_ecorr_outcore_metal(rpa: Incomplete, freqs: _ArrayLike, wts: _ArrayLike) -> Incomplete: ...
def get_rpa_exx(rpa: Incomplete, acfd: bool = ..., correction_only: bool = ...) -> Incomplete: ...

class KURPA(pyscf.pbc.gw.krpa.KRPA):
    e_tot: Incomplete
    e_hf: Incomplete
    e_corr: Incomplete
    _keys: set[Any]
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    @property
    def nocc(self) -> tuple[Incomplete, Incomplete]: ...
    @nocc.setter
    def nocc(self, value: Incomplete) -> None: ...
    @property
    def nmo(self) -> tuple[int, int]: ...
    @nmo.setter
    def nmo(self, value: Incomplete) -> None: ...
    def kernel(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., nw: int | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_grids(self, alg: str | None = ..., nw: int | None = ..., mo_energy: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_q_mesh(self, mo_energy: _ArrayLike, mo_coeff: _ArrayLike) -> tuple[_Array, _Array, _Array, int]: ...
    def get_acfd_exx(self, correction_only: bool = ...) -> Incomplete: ...
    def get_nocc(self, per_kpoint: bool = ...) -> Incomplete: ...
    def get_nmo(self, per_kpoint: bool = ...) -> Incomplete: ...
    def get_frozen_mask(self) -> list[Any]: ...
