# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gw.ugw_ac
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.lib import logger as logger
from pyscf import scf as scf
from pyscf import dft as dft
from pyscf.gw.ugw_ac import UGWAC as UGWAC
from pyscf.gw.ugw_ac import get_rho_response as get_rho_response
from pyscf.gw.ugw_ac import set_frozen_orbs as set_frozen_orbs
from pyscf.gw.ugw_ac import _mo_energy_without_core as _mo_energy_without_core
from pyscf.gw.ugw_ac import _mo_without_core as _mo_without_core
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.gw.utils.gw_np_helper import mkslice as mkslice
from pyscf.gw.utils.gw_np_helper import get_id_minus_pi as get_id_minus_pi
from pyscf.gw.utils.gw_np_helper import get_id_minus_pi_inv_minus_id as get_id_minus_pi_inv_minus_id
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(gw: Incomplete, load_chk: str | None = ...) -> tuple[bool, Incomplete, Incomplete]: ...
def get_sigma_diag(ef: float, ep: float, s: int, p: int, mo_energy: _ArrayLike, Lpqa: _ArrayLike, Lpqb: _ArrayLike, Lia_a: _ArrayLike, Lia_b: _ArrayLike, Wmn_s: _ArrayLike, freqs: _ArrayLike, wts: _ArrayLike, eta: float) -> Incomplete: ...
def get_sigmaR_diag(mo_energy: _ArrayLike, omega: float, s: int, orbp: int, ef: float, Lpqa: _ArrayLike, Lpqb: _ArrayLike, Lia_a: _ArrayLike, Lia_b: _ArrayLike, eta: float) -> Incomplete: ...
def get_WmnI_diag(gw: Incomplete, orbs: list[Any], Lpqa: _ArrayLike, Lpqb: _ArrayLike, Lia_a: _ArrayLike, Lia_b: _ArrayLike, freqs: _ArrayLike) -> list[Any]: ...
def get_rho_response_R(eia_a: _ArrayLike, eia_b: _ArrayLike, omega: float, Lia_a: _ArrayLike, Lia_b: _ArrayLike, eta: float) -> _Array: ...

class UGWCD(pyscf.gw.ugw_ac.UGWAC):
    chkfile: Incomplete
    converged: Incomplete
    conv_inds: Incomplete
    mo_energy: Incomplete
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., auxbasis: Incomplete = ..., chkfile: str | bool | None = ...) -> None: ...
    def kernel(self) -> None: ...
    def get_sigma_exchange(self, mo_coeff: _ArrayLike) -> _Array: ...
