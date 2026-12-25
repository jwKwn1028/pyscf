# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.data import elements as elements
from pyscf.lib import logger as logger

_DFT3C_METHODS: Incomplete
def dft3c(mf: pyscf.scf.hf.SCF, method: str = ...) -> Incomplete: ...

class DFT3C:
    _keys: set[Any]
    with_df: Incomplete
    xc: Incomplete
    mo_coeff: Incomplete
    mo_occ: Incomplete
    method3c: str
    def __init__(self, mf: pyscf.scf.hf.SCF, method: str = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
    def _apply_dft3c(self, method: Incomplete) -> None: ...
    @property
    def method(self) -> str: ...
    @method.setter
    def method(self, value: Incomplete) -> None: ...
    def undo_dft3c(self) -> Incomplete: ...
