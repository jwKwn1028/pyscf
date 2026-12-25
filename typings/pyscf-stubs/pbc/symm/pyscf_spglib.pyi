# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell

_Array: TypeAlias = NDArray[Any]

msg: str
def cell_to_spgcell(cell: pyscf.pbc.gto.cell.Cell) -> tuple[_Array, Incomplete, list[Any], Incomplete]: ...
get_spacegroup: Incomplete
get_symmetry: Incomplete
get_symmetry_dataset: Incomplete
