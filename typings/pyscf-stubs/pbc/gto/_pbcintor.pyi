# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from typing_extensions import Self
import pyscf.pbc.gto.cell

from pyscf import lib as lib

libpbc: Incomplete
def _fpointer(name: Incomplete) -> Incomplete: ...

class PBCOpt:
    _this: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell) -> None: ...
    def init_rcut_cond(self, cell: pyscf.pbc.gto.cell.Cell, precision: float | None = ...) -> Self: ...
    def del_rcut_cond(self) -> Self: ...

class _CPBCOpt(Incomplete):
    _fields_: list[Any]
