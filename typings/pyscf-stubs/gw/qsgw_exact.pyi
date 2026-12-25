# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gw.gw_ac
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import dft as dft
from pyscf import scf as scf
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib import logger as logger
from pyscf.lib.misc import temporary_env as temporary_env
from pyscf.gw.gw_ac import GWAC as GWAC
from pyscf.gw.gw_exact_df import diagonalize_phrpa as diagonalize_phrpa
from pyscf.gw.gw_exact_df import get_transition_density as get_transition_density
from pyscf.gw.gw_exact_df import get_sigma as get_sigma

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(gw: Incomplete) -> None: ...

class QSGWExact(pyscf.gw.gw_ac.GWAC):
    Lpq_ao: Incomplete
    RPAE: Incomplete
    mode: str
    diis_file: Incomplete
    diis_space: Incomplete
    conv_tol: float
    max_cycle: Incomplete
    _keys: set[Any]
    mo_energy: _Array
    def __init__(self, mf: pyscf.scf.hf.SCF, auxbasis: Incomplete = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    def kernel(self) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> _Array: ...
    def loop_ao2mo(self, mo_coeff: _ArrayLike | None = ..., ijslice: Incomplete = ..., blksize: int | None = ...) -> _Array: ...
    def get_sigma_exchange(self, mo_coeff: _ArrayLike) -> _Array: ...
