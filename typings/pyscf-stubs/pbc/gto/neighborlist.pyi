# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell

from pyscf import lib as lib
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]

libpbc: Incomplete
def build_neighbor_list_for_shlpairs(cell: pyscf.pbc.gto.cell.Cell, cell1: Incomplete = ..., Ls: Incomplete = ..., ish_rcut: Incomplete = ..., jsh_rcut: Incomplete = ..., hermi: int = ..., precision: float | None = ...) -> Incomplete: ...
def free_neighbor_list(nl: Incomplete) -> None: ...
def neighbor_list_to_ndarray(cell: pyscf.pbc.gto.cell.Cell, cell1: Incomplete, nl: Incomplete) -> tuple[_Array, _Array]: ...

class _CNeighborPair(Incomplete):
    _fields_: list[Any]

class _CNeighborList(Incomplete):
    _fields_: list[Any]

class _CNeighborListOpt(Incomplete):
    _fields_: list[Any]

class NeighborListOpt:
    _this: Incomplete
    nl: Incomplete
    cell: pyscf.pbc.gto.cell.Cell
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell) -> None: ...
    def build(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., cell1: Incomplete = ..., Ls: Incomplete = ..., ish_rcut: Incomplete = ..., jsh_rcut: Incomplete = ..., hermi: int = ..., precision: float | None = ..., set_nl: bool = ..., set_optimizer: bool = ...) -> None: ...
    def reset(self, free_nl: bool = ...) -> None: ...
