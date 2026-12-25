# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf import scf as scf
from pyscf import lib as lib

_Array: TypeAlias = NDArray[Any]


class Chooser:
    fixed: bool
    verbose: Incomplete
    max_size: Incomplete
    entropies: Incomplete
    occ: Incomplete
    orbs: Incomplete
    log: pyscf.lib.logger.Logger
    def __init__(self, orbs: Incomplete, occ: Incomplete, entropies: Incomplete, max_size: Incomplete = ..., fixed: bool = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> None: ...
    def _ncsf(self, nactel: Incomplete, norbs: Incomplete) -> Incomplete: ...
    def _calc_ncsf(self, active_idx: Incomplete) -> Incomplete: ...
    def _as_is_reasonable(self, active_idx: Incomplete) -> bool: ...
    def kernel(self) -> tuple[Incomplete, Incomplete, _Array, Incomplete]: ...

class APC:
    fixed: bool
    verbose: Incomplete
    max_size: Incomplete
    eps: float
    n: int
    mf: Incomplete
    log: pyscf.lib.logger.Logger
    active_idx: Incomplete
    entropies: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF, max_size: Incomplete = ..., n: Incomplete = ..., fixed: bool = ..., eps: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> None: ...
    def _apc(self, orbs: Incomplete, occ: Incomplete, f_mo: Incomplete, k_mo: Incomplete) -> _Array: ...
    def _calc_apc_entropies(self, mf: pyscf.scf.hf.SCF) -> _Array: ...
    def kernel(self) -> tuple[Incomplete, Incomplete, _Array]: ...
