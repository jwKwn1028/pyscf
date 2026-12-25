# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gw.gw_ac
import pyscf.scf.hf

from pyscf import dft as dft
from pyscf import scf as scf
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.gw.gw_ac import GWAC as GWAC
from pyscf.gw.gw_ac import set_frozen_orbs as set_frozen_orbs
from pyscf.gw.gw_ac import _mo_energy_without_core as _mo_energy_without_core
from pyscf.gw.gw_ac import _mo_without_core as _mo_without_core
from pyscf.gw.gw_ac import get_sigma as get_sigma
from pyscf.gw.gw_ac import get_sigma_outcore as get_sigma_outcore
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.gw.utils.ac_grid import PadeAC as PadeAC
from pyscf.gw.utils.ac_grid import TwoPoleAC as TwoPoleAC

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(gw: Incomplete) -> None: ...

class QSGW(pyscf.gw.gw_ac.GWAC):
    hf_obj: Incomplete
    vsig: Incomplete
    Lpq_ao: Incomplete
    load_chkfile: Incomplete
    chkfile: Incomplete
    diis_file: Incomplete
    diis_space: Incomplete
    conv_tol: float
    max_cycle: Incomplete
    mode: str
    ac_pade_npts: Incomplete
    nw: Incomplete
    _keys: set[Any]
    mo_energy: _Array
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., auxbasis: Incomplete = ...) -> None: ...
    def dump_flags(self) -> None: ...
    def dump_chk(self) -> None: ...
    def kernel(self) -> None: ...
    def set_hf_object(self) -> Incomplete: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> _Array: ...
    def loop_ao2mo(self, mo_coeff: _ArrayLike | None = ..., ijslice: Incomplete = ..., blksize: int | None = ...) -> _Array: ...
    def get_sigma_exchange(self, mo_coeff: _ArrayLike) -> _Array: ...
