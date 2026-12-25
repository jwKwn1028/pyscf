# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.data import radii as radii
from pyscf.solvent import pcm as pcm
from pyscf.solvent import smd_experiment as _smd_experiment_smd
from pyscf.solvent.grad import pcm as _pcm_pcm_grad
from pyscf.solvent.smd_experiment import sigma_water as sigma_water
from pyscf.solvent.smd_experiment import sigma_n as sigma_n
from pyscf.solvent.smd_experiment import sigma_alpha as sigma_alpha
from pyscf.solvent.smd_experiment import sigma_beta as sigma_beta
from pyscf.solvent.smd_experiment import r_zz as r_zz
from pyscf.solvent.smd_experiment import swtich_function as swtich_function
from pyscf.solvent.smd import hartree2kcal as hartree2kcal
from pyscf.solvent._solvent_data import solvent_db as solvent_db

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

smd = _smd_experiment_smd
pcm_grad = _pcm_pcm_grad
def grad_swtich_function(R: Incomplete, r: Incomplete, dr: Incomplete) -> Incomplete: ...
def atomic_surface_tension(symbols: Incomplete, coords: _ArrayLike, n: Incomplete, alpha: Incomplete, beta: Incomplete, water: bool = ...) -> _Array: ...
def get_cds(smdobj: Incomplete) -> _Array: ...
