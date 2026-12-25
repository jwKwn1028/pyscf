# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf.pbc.lib import kpts_helper as kpts_helper

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

DEBUG: int

class unique_pqr_list:
    uniqueList: Incomplete
    nUnique: Incomplete
    equivalentList: _Array
    operations: _Array
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> None: ...
    def get_uniqueList(self) -> Incomplete: ...
    def get_irrVec(self, kp: Incomplete, kq: Incomplete, kr: Incomplete) -> Incomplete: ...
    def get_transformation(self, kp: Incomplete, kq: Incomplete, kr: Incomplete) -> Incomplete: ...
    def transform_irr2full(self, invec: Incomplete, kp: Incomplete, kq: Incomplete, kr: Incomplete) -> Incomplete: ...
