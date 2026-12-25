# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf.data import radii as radii
from pyscf.lib import logger as logger
from pyscf.solvent import pcm as pcm
from pyscf.solvent.smd import hartree2kcal as hartree2kcal
from pyscf.solvent._solvent_data import solvent_db as solvent_db

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

sigma_water: Incomplete
sigma_n: Incomplete
sigma_alpha: Incomplete
sigma_beta: Incomplete
sigma_gamma: float
sigma_phi2: float
sigma_psi2: float
sigma_beta2: float
gamma0: float
r_zz: Incomplete
def swtich_function(R: Incomplete, r: Incomplete, dr: Incomplete) -> int: ...
def atomic_surface_tension(symbols: Incomplete, coords: _ArrayLike, n: Incomplete, alpha: Incomplete, beta: Incomplete, water: bool = ...) -> _Array: ...
def molecular_surface_tension(beta: Incomplete, gamma: Incomplete, phi: Incomplete, psi: Incomplete) -> Incomplete: ...
def naive_sasa(mol: pyscf.gto.mole.MoleBase, rad: Incomplete) -> _Array: ...
def get_cds(smdobj: Incomplete) -> Incomplete: ...
