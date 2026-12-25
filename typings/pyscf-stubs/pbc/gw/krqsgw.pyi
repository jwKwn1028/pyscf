# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gw.krgw_ac
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.pbc import df as df
from pyscf.pbc import dft as dft
from pyscf.pbc import scf as scf
from pyscf.pbc.lib import chkfile as chkfile
from pyscf import scf as _scf_mol_scf
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.gw.utils.ac_grid import PadeAC as PadeAC
from pyscf.gw.utils.ac_grid import TwoPoleAC as TwoPoleAC
from pyscf.pbc.gw.krgw_ac import KRGWAC as KRGWAC
from pyscf.pbc.gw.krgw_ac import get_sigma as get_sigma
from pyscf.pbc.gw.krgw_ac import get_ef as get_ef
from pyscf.pbc.gw.krgw_ac import _mo_energy_frozen as _mo_energy_frozen
from pyscf.pbc.gw.krgw_ac import _mo_frozen as _mo_frozen
from pyscf.pbc.gw.krgw_ac import _mo_occ_frozen as _mo_occ_frozen
from pyscf.pbc.gw.krgw_ac import set_frozen_orbs as set_frozen_orbs

_Array: TypeAlias = NDArray[Any]

mol_scf = _scf_mol_scf
def kernel(gw: Incomplete) -> None: ...

class KRQSGW(pyscf.pbc.gw.krgw_ac.KRGWAC):
    veff: Incomplete
    vsig: Incomplete
    converged: bool
    load_chkfile: Incomplete
    chkfile: Incomplete
    diis_file: Incomplete
    diis_start_cycle: Incomplete
    diis_space: Incomplete
    conv_tol: float
    max_cycle: Incomplete
    mode: str
    fc: Incomplete
    ac_pade_npts: Incomplete
    nw: Incomplete
    _keys: set[Any]
    frozen: list[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ...) -> None: ...
    def dump_flags(self) -> None: ...
    def _finalize(self) -> None: ...
    def dump_chk(self) -> None: ...
    def kernel(self) -> None: ...
    def set_frozen_orbs(self) -> None: ...
