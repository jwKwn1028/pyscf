# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf import df as df
from pyscf.dft import numint as numint

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

RESOLUTION: Incomplete
BOX_MARGIN: float
ORIGIN: Incomplete
EXTENT: Incomplete
def density(mol: pyscf.gto.mole.MoleBase, outfile: str, dm: _ArrayLike, nx: int = ..., ny: int = ..., nz: int = ..., resolution: float = ..., margin: Incomplete = ...) -> _Array: ...
def orbital(mol: pyscf.gto.mole.MoleBase, outfile: str, coeff: _ArrayLike, nx: int = ..., ny: int = ..., nz: int = ..., resolution: float = ..., margin: Incomplete = ...) -> _Array: ...
def mep(mol: pyscf.gto.mole.MoleBase, outfile: str, dm: _ArrayLike, nx: int = ..., ny: int = ..., nz: int = ..., resolution: float = ..., margin: Incomplete = ...) -> _Array: ...

class Cube:
    zs: Incomplete
    ys: Incomplete
    xs: Incomplete
    nz: int
    ny: int
    nx: int
    boxorig: Incomplete
    box: _Array
    mol: pyscf.gto.mole.MoleBase
    def __init__(self, mol: pyscf.gto.mole.MoleBase, nx: Incomplete = ..., ny: Incomplete = ..., nz: Incomplete = ..., resolution: Incomplete = ..., margin: Incomplete = ..., origin: Incomplete = ..., extent: Incomplete = ...) -> None: ...
    def get_coords(self) -> _Array: ...
    def get_ngrids(self) -> Incomplete: ...
    def get_volume_element(self) -> Incomplete: ...
    def write(self, field: Incomplete, fname: Incomplete, comment: Incomplete = ...) -> None: ...
    def read(self, cube_file: Incomplete) -> _Array: ...
