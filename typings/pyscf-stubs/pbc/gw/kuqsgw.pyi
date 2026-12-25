# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
import pyscf.pbc.gw.krqsgw

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.pbc import df as df
from pyscf.pbc import scf as scf
from pyscf.pbc.mp.kump2 import get_frozen_mask as get_frozen_mask
from pyscf import scf as _scf_mol_scf
from pyscf.gw.utils.ac_grid import _get_scaled_legendre_roots as _get_scaled_legendre_roots
from pyscf.gw.utils.ac_grid import PadeAC as PadeAC
from pyscf.gw.utils.ac_grid import TwoPoleAC as TwoPoleAC
from pyscf.pbc.gw.kugw_ac import _mo_frozen as _mo_frozen
from pyscf.pbc.gw.kugw_ac import _mo_energy_frozen as _mo_energy_frozen
from pyscf.pbc.gw.kugw_ac import _mo_occ_frozen as _mo_occ_frozen
from pyscf.pbc.gw.kugw_ac import get_sigma as get_sigma
from pyscf.pbc.gw.kugw_ac import get_ef as get_ef
from pyscf.pbc.gw.kugw_ac import set_frozen_orbs as set_frozen_orbs
from pyscf.pbc.gw.krqsgw import KRQSGW as KRQSGW

mol_scf = _scf_mol_scf
def kernel(gw: Incomplete) -> None: ...

class KUQSGW(pyscf.pbc.gw.krqsgw.KRQSGW):
    fc: Incomplete
    ac_pade_npts: Incomplete
    nw: Incomplete
    frozen: list[Any]
    _keys: set[Any]
    def dump_flags(self) -> None: ...
    def _finalize(self) -> None: ...
    @property
    def nocc(self) -> tuple[Incomplete, Incomplete]: ...
    @nocc.setter
    def nocc(self, value: Incomplete) -> None: ...
    @property
    def nmo(self) -> tuple[int, int]: ...
    @nmo.setter
    def nmo(self, value: Incomplete) -> None: ...
    def kernel(self) -> None: ...
    def set_frozen_orbs(self) -> None: ...
