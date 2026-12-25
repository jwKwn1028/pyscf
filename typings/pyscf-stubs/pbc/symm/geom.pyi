# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell

from pyscf import lib as lib
from pyscf.gto import mole as mole

_Array: TypeAlias = NDArray[Any]

SYMPREC: float
def search_point_group_ops(cell: pyscf.pbc.gto.cell.Cell, tol: float = ...) -> _Array: ...
def search_space_group_ops(cell: pyscf.pbc.gto.cell.Cell, rotations: Incomplete = ..., tol: float = ...) -> list[Any]: ...
def get_crystal_class(cell: pyscf.pbc.gto.cell.Cell, ops: Incomplete = ..., tol: float = ...) -> tuple[Incomplete, Incomplete]: ...
