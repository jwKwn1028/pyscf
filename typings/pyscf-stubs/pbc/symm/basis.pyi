# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf.pbc.symm import symmetry as symmetry
from pyscf.pbc.symm.group import PGElement as PGElement
from pyscf.pbc.symm.group import PointGroup as PointGroup

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _symm_adapted_basis(cell: pyscf.pbc.gto.cell.Cell, kpt_scaled: Incomplete, pg: Incomplete, spg_ops: Incomplete, Dmats: Incomplete, tol: float = ...) -> tuple[list[Any], list[Any]]: ...
def _gram_schmidt(v: Incomplete, tol: float = ...) -> _Array: ...
def symm_adapted_basis(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, tol: float = ...) -> tuple[list[Any], list[Any]]: ...
