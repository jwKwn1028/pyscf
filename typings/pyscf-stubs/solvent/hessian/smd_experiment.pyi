# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.solvent.grad import smd as _smd_smd_grad
from pyscf.solvent.smd_experiment import sigma_water as sigma_water
from pyscf.solvent.smd_experiment import sigma_n as sigma_n
from pyscf.solvent.smd_experiment import sigma_alpha as sigma_alpha
from pyscf.solvent.smd_experiment import sigma_beta as sigma_beta
from pyscf.solvent.smd_experiment import r_zz as r_zz
from pyscf.solvent.smd_experiment import swtich_function as swtich_function

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

smd_grad = _smd_smd_grad
def hess_swtich_function(R: Incomplete, r: Incomplete, dr: Incomplete) -> _Array: ...
def atomic_surface_tension(symbols: Incomplete, coords: _ArrayLike, n: Incomplete, alpha: Incomplete, beta: Incomplete, water: bool = ...) -> _Array: ...
