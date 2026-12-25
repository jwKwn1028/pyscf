# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf import df as df
from pyscf import dft as dft
from pyscf import lib as lib
from pyscf import scf as scf
from pyscf.ao2mo._ao2mo import nr_e2 as nr_e2
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.mp.mp2 import get_nocc as get_nocc
from pyscf.mp.mp2 import get_nmo as get_nmo
from pyscf.mp.mp2 import get_frozen_mask as get_frozen_mask
from pyscf.scf.smearing import _fermi_smearing_occ as _fermi_smearing_occ
from pyscf.scf.smearing import _gaussian_smearing_occ as _gaussian_smearing_occ
from pyscf.scf.smearing import _smearing_optimize as _smearing_optimize
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.gw.utils.ac_grid import PadeAC as PadeAC
from pyscf.gw.utils.ac_grid import TwoPoleAC as TwoPoleAC
from pyscf.gw.utils.gw_np_helper import get_id_minus_pi_inv as get_id_minus_pi_inv
from pyscf.gw.utils.gw_np_helper import mkslice as mkslice
from pyscf.gw.utils.gw_np_helper import addto_diagonal as addto_diagonal

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(gw: Incomplete) -> None: ...
def get_rho_response(omega: float, mo_energy: _ArrayLike, Lia: Incomplete, out: _Array | None = ...) -> _Array: ...
def get_rho_response_metal(omega: float, mo_energy: _ArrayLike, mo_occ: _ArrayLike, Lpq: _ArrayLike, out: _Array | None = ...) -> _Array: ...
def get_sigma(gw: Incomplete, orbs: list[Any], Lpq: _ArrayLike, quad_freqs: _ArrayLike, quad_wts: _ArrayLike, ef: float, mo_energy: _ArrayLike, mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., iw_cutoff: float | None = ..., eval_freqs: _ArrayLike | None = ..., mo_energy_w: _ArrayLike | None = ..., fullsigma: bool = ...) -> tuple[_Array, _Array]: ...
def get_sigma_outcore(gw: Incomplete, orbs: list[Any], quad_freqs: _ArrayLike, quad_wts: _ArrayLike, ef: float, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike | None = ..., iw_cutoff: float | None = ..., eval_freqs: _ArrayLike | None = ..., mo_energy_w: _ArrayLike | None = ..., fullsigma: bool = ...) -> tuple[_Array, _Array]: ...
def get_g0(omega: float, mo_energy: _ArrayLike, eta: float) -> _Array: ...
def _mo_energy_without_core(gw: Incomplete, mo_energy: _ArrayLike) -> Incomplete: ...
def _mo_without_core(gw: Incomplete, mo: _ArrayLike) -> _Array: ...
def set_frozen_orbs(gw: Incomplete) -> None: ...

class GWAC(pyscf.lib.misc.StreamObject):
    acobj: Incomplete
    sigmaI: Incomplete
    ef: Incomplete
    wts: Incomplete
    freqs: Incomplete
    vxc: Incomplete
    vk: Incomplete
    Lpq: Incomplete
    mo_occ: _Array
    mo_coeff: _Array
    mo_energy: Incomplete
    orbs_frz: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    writefile: Incomplete
    qpe_linearized_range: list[Any]
    qpe_linearized: Incomplete
    qpe_tol: float
    qpe_max_iter: Incomplete
    ac_idx: Incomplete
    ac_pes_disp: Incomplete
    ac_pes_maxiter: Incomplete
    ac_pes_mmax: Incomplete
    ac_pade_step_ratio: float
    ac_pade_npts: Incomplete
    ac_iw_cutoff: float
    ac: str
    nw2: Incomplete
    nw: Incomplete
    eta: float
    segsize: Incomplete
    outcore: Incomplete
    vhf_df: Incomplete
    rdm: Incomplete
    fullsigma: Incomplete
    orbs: Incomplete
    frozen: Incomplete
    auxbasis: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    _scf: pyscf.scf.hf.SCF
    mol: pyscf.gto.mole.MoleBase
    with_df: Incomplete
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., auxbasis: Incomplete = ...) -> None: ...
    def dump_flags(self) -> None: ...
    @property
    def nocc(self) -> Incomplete: ...
    @nocc.setter
    def nocc(self, value: Incomplete) -> None: ...
    @property
    def nmo(self) -> Incomplete: ...
    @nmo.setter
    def nmo(self, value: Incomplete) -> None: ...
    def kernel(self) -> None: ...
    def initialize_df(self, auxbasis: str | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def loop_ao2mo(self, mo_coeff: _ArrayLike | None = ..., ijslice: Incomplete = ..., blksize: int | None = ...) -> Incomplete: ...
    def get_ef(self, mo_energy: _ArrayLike | None = ...) -> Incomplete: ...
    def energy_tot(self) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def make_rdm1(self, ao_repr: bool = ..., mode: str = ...) -> _Array: ...
    def make_gf(self, omega: float, eta: float = ..., mode: str = ...) -> tuple[_Array, _Array, Incomplete]: ...
    def get_sigma_exchange(self, mo_coeff: _ArrayLike) -> Incomplete: ...
    def setup_evaluation_grid(self, fallback_freqs: _ArrayLike | None = ..., fallback_wts: _ArrayLike | None = ...) -> _Array: ...
    def get_nocc(self) -> Incomplete: ...
    def get_nmo(self) -> Incomplete: ...
    def get_frozen_mask(self) -> Incomplete: ...
