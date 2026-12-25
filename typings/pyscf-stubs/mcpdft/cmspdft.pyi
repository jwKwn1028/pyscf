# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf import gto as gto
from pyscf import dft as dft
from pyscf import ao2mo as ao2mo
from pyscf import fci as fci
from pyscf import mcscf as mcscf
from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.mcscf.addons import StateAverageMCSCFSolver as StateAverageMCSCFSolver
from pyscf.mcscf.addons import state_average_mix as state_average_mix
from pyscf.mcscf.addons import state_average_mix_ as state_average_mix_
from pyscf.mcscf.addons import state_average as state_average
from pyscf.fci import direct_spin1 as direct_spin1
from pyscf import mcpdft as mcpdft

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def coulomb_tensor(mc: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., h2eff: _ArrayLike | None = ..., eris: Incomplete = ...) -> _Array | Any: ...
def e_coul(mc: Incomplete, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., h2eff: _ArrayLike | None = ..., eris: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
def _e_coul(w_IJKL: Incomplete, nroots: int) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def e_coul_o0(mc: Incomplete, ci: Incomplete) -> tuple[Incomplete, Incomplete, _Array]: ...
