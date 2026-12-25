# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
import pyscf.lib.misc

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc import gto as gto
from pyscf.pbc.tools.pyscf_ase import pyscf_to_ase_atoms as pyscf_to_ase_atoms
from pyscf.pbc.tools.pyscf_ase import PySCF as PySCF

def kernel(method: Incomplete, target: str | None = ..., logfile: Incomplete = ..., fmax: float = ..., max_steps: int = ...) -> tuple[Incomplete, Incomplete]: ...

class GeometryOptimizer(pyscf.lib.misc.StreamObject):
    logfile: Incomplete
    target: str | None
    fmax: float
    max_steps: int
    converged: bool
    method: Incomplete
    _keys: set[Any]
    def __init__(self, method: Incomplete) -> None: ...
    @property
    def max_cycle(self) -> int: ...
    @property
    def cell(self) -> Incomplete: ...
    @cell.setter
    def cell(self, value: Incomplete) -> None: ...
    @property
    def mol(self) -> Incomplete: ...
    @mol.setter
    def mol(self, value: Incomplete) -> None: ...
    def kernel(self) -> Incomplete: ...
    def optimize(self) -> Incomplete: ...
