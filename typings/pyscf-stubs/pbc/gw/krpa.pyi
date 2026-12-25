# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.ao2mo._ao2mo import r_e2 as r_e2
from pyscf.ao2mo.incore import _conc_mos as _conc_mos
from pyscf.pbc import scf as scf
from pyscf.pbc import tools as tools
from pyscf.pbc.mp.kmp2 import get_nocc as get_nocc
from pyscf.pbc.mp.kmp2 import get_nmo as get_nmo
from pyscf.pbc.mp.kmp2 import get_frozen_mask as get_frozen_mask
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.pbc.gw.krgw_ac import get_rho_response as get_rho_response
from pyscf.pbc.gw.krgw_ac import get_rho_response_head as get_rho_response_head
from pyscf.pbc.gw.krgw_ac import get_rho_response_wing as get_rho_response_wing
from pyscf.pbc.gw.krgw_ac import get_qij as get_qij
from pyscf.pbc.gw.krgw_ac import _mo_occ_frozen as _mo_occ_frozen
from pyscf.pbc.gw.krgw_ac import _mo_energy_frozen as _mo_energy_frozen
from pyscf.pbc.gw.krgw_ac import _mo_frozen as _mo_frozen
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(rpa: Incomplete, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, nw: int | None = ..., with_e_hf: float | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def get_idx_metal(mo_occ: _ArrayLike, threshold: float = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def get_rho_response_metal(omega: float, mo_energy: _ArrayLike, mo_occ: _ArrayLike, Lpq: Incomplete, kidx: list[Any]) -> _Array: ...
def rho_accum_inner(Pi: Incomplete, eia: _ArrayLike, omega: float, Lov: Incomplete, alpha: float = ..., fia: _ArrayLike | None = ...) -> None: ...
def rho_wing_accum_inner(Pi_P0: Incomplete, eia: _ArrayLike, omega: float, Lov: Incomplete, qov: Incomplete, alpha: float = ...) -> None: ...
def get_rpa_ecorr(rpa: Incomplete, freqs: _ArrayLike, wts: _ArrayLike) -> Incomplete: ...
def get_rpa_ecorr_outcore(rpa: Incomplete, freqs: _ArrayLike, wts: _ArrayLike) -> Incomplete: ...
def get_rpa_ecorr_outcore_metal(rpa: Incomplete, freqs: _ArrayLike, wts: _ArrayLike) -> Incomplete: ...
def get_rpa_ecorr_w(Pi_w: Incomplete, wts_w: float) -> Incomplete: ...
def get_rpa_exx(rpa: Incomplete, acfd: bool = ..., correction_only: bool = ...) -> Incomplete: ...
def get_kconserv_ria_efficient(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, tol: float = ...) -> _Array: ...

class KRPA(pyscf.lib.misc.StreamObject):
    with_df: Incomplete
    e_tot: Incomplete
    e_hf: Incomplete
    e_corr: Incomplete
    mo_occ: _Array
    mo_coeff: _Array
    mo_energy: _Array
    nkpts: Incomplete
    kpts: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    acfd_exx: Incomplete
    fc_grid: Incomplete
    fc: Incomplete
    segsize: Incomplete
    outcore: Incomplete
    grids_alg: str
    frozen: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    _scf: pyscf.scf.hf.SCF
    mol: pyscf.gto.mole.MoleBase
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    @property
    def nocc(self) -> Incomplete: ...
    @nocc.setter
    def nocc(self, value: Incomplete) -> None: ...
    @property
    def nmo(self) -> Incomplete: ...
    @nmo.setter
    def nmo(self, value: Incomplete) -> None: ...
    def kernel(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., nw: int | None = ..., with_e_hf: float | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_grids(self, alg: str | None = ..., nw: int | None = ..., mo_energy: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_q_mesh(self, mo_energy: _ArrayLike, mo_coeff: _ArrayLike) -> Incomplete: ...
    def get_acfd_exx(self, correction_only: bool = ...) -> Incomplete: ...
    def get_nocc(self, per_kpoint: bool = ...) -> Incomplete: ...
    def get_nmo(self, per_kpoint: bool = ...) -> Incomplete: ...
    def get_frozen_mask(self) -> list[Any]: ...
