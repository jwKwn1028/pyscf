# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.ao2mo.incore import _conc_mos as _conc_mos
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.pbc import df as df
from pyscf.pbc import dft as dft
from pyscf.pbc.mp.kmp2 import get_frozen_mask as get_frozen_mask
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.gw.utils.ac_grid import PadeAC as PadeAC
from pyscf.gw.utils.ac_grid import TwoPoleAC as TwoPoleAC
from pyscf.gw.utils.gw_np_helper import mkslice as mkslice
from pyscf.gw.utils.gw_np_helper import array_scale as array_scale

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(gw: Incomplete) -> None: ...
def get_rho_response(omega: float, mo_energy: _ArrayLike, Lia: Incomplete, kidx: list[Any]) -> _Array: ...
def get_rho_response_metal(omega: float, mo_energy: _ArrayLike, mo_occ: _ArrayLike, Lpq: _ArrayLike, kidx: list[Any]) -> _Array: ...
def get_rho_response_head(omega: float, mo_energy: _ArrayLike, qij: _ArrayLike) -> Incomplete: ...
def get_rho_response_wing(omega: float, mo_energy: _ArrayLike, Lia: Incomplete, qij: _ArrayLike) -> _Array: ...
def get_qij(gw: Incomplete, q: float, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, uniform_grids: bool = ...) -> _Array: ...
def get_sigma(gw: Incomplete, freqs: _ArrayLike, wts: _ArrayLike, ef: float, mo_energy: _ArrayLike, orbs: list[Any] | None = ..., kptlist: list[Any] | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., iw_cutoff: complex | None = ..., fullsigma: bool = ...) -> tuple[_Array, _Array]: ...
def get_sigma_outcore(gw: Incomplete, freqs: _ArrayLike, wts: _ArrayLike, ef: float, mo_energy: _ArrayLike, orbs: list[Any] | None = ..., kptlist: list[Any] | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., iw_cutoff: complex | None = ..., fullsigma: bool = ...) -> tuple[_Array, _Array]: ...
def get_sigma_exchange(gw: Incomplete, mo_coeff_full: Incomplete = ..., mo_occ_full: Incomplete = ...) -> _Array: ...
def get_ef(kmf: Incomplete, mo_energy: _ArrayLike) -> Incomplete: ...
def get_g0_k(omega: float, mo_energy: _ArrayLike, eta: float) -> _Array: ...
def make_gf(gw: Incomplete, omega: float, eta: float) -> tuple[_Array, _Array, _Array]: ...
def make_rdm1_linear(gw: Incomplete, ao_repr: bool = ...) -> Incomplete: ...
def _mo_energy_frozen(gw: Incomplete, mo_energy: _ArrayLike) -> _Array: ...
def _mo_frozen(gw: Incomplete, mo: _ArrayLike) -> _Array: ...
def _mo_occ_frozen(gw: Incomplete, mo_occ: _ArrayLike) -> _Array: ...
def set_frozen_orbs(gw: Incomplete) -> None: ...

class KRGWAC(pyscf.lib.misc.StreamObject):
    sigmaI: Incomplete
    omega_fit: Incomplete
    ac_coeff: Incomplete
    acobj: Incomplete
    ef: Incomplete
    wts: Incomplete
    freqs: Incomplete
    vxc: Incomplete
    vk: Incomplete
    mo_occ: _Array | None
    mo_coeff: _Array | None
    mo_energy: _Array | None
    nkpts: Incomplete
    kpts: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    with_df: Incomplete
    writefile: Incomplete
    qpe_linearized_range: list[Any]
    qpe_linearized: Incomplete
    qpe_tol: float
    qpe_max_iter: Incomplete
    ac_pade_step_ratio: float
    ac_pade_npts: Incomplete
    ac_iw_cutoff: float
    ac: str
    nw: Incomplete
    eta: float
    outcore: Incomplete
    fc_grid: Incomplete
    fc: Incomplete
    vhf_df: Incomplete
    rdm: Incomplete
    fullsigma: Incomplete
    kptlist: Incomplete
    orbs_frz: Incomplete
    orbs: Incomplete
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
    def kernel(self, orbs: list[Any] | None = ..., kptlist: list[Any] | None = ...) -> None: ...
    def set_frozen_orbs(self) -> None: ...
    def make_rdm1(self, ao_repr: bool = ...) -> Incomplete: ...
    def make_gf(self, omega: float, eta: float) -> tuple[_Array, _Array, _Array]: ...
    def get_sigma_exchange(self, mo_coeff_full: Incomplete = ..., mo_occ_full: Incomplete = ...) -> _Array: ...
