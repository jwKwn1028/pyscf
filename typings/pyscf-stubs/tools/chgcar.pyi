# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.tools.cubegen

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.pbc import gto as _gto_pbcgto
from pyscf.tools import cubegen as cubegen

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbcgto = _gto_pbcgto
RESOLUTION: Incomplete
BOX_MARGIN: Incomplete
def density(cell: Incomplete, outfile: str, dm: _ArrayLike, nx: int = ..., ny: int = ..., nz: int = ..., resolution: Incomplete = ...) -> None: ...
def orbital(cell: Incomplete, outfile: str, coeff: Incomplete, nx: int = ..., ny: int = ..., nz: int = ..., resolution: Incomplete = ...) -> None: ...

class CHGCAR(pyscf.tools.cubegen.Cube):
    vol: float
    boxorig: _Array
    cell: pyscf.pbc.gto.cell.Cell
    def __init__(self, cell: Incomplete, nx: Incomplete = ..., ny: Incomplete = ..., nz: Incomplete = ..., resolution: Incomplete = ..., margin: Incomplete = ...) -> None: ...
    def get_coords(self) -> _Array: ...
    def write(self, field: Incomplete, fname: Incomplete, comment: Incomplete = ...) -> None: ...
    def read(self, chgcar_file: Incomplete) -> Incomplete: ...
