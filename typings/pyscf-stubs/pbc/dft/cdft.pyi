# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import lo as lo
from pyscf.pbc import gto as gto
from pyscf.pbc import dft as dft

_Array: TypeAlias = NDArray[Any]

def cdft(mf: pyscf.scf.hf.SCF, cell: pyscf.pbc.gto.cell.Cell, offset: Incomplete, orbital: Incomplete, basis: Incomplete = ...) -> pyscf.scf.hf.SCF: ...
def fast_iao_mullikan_pop(mf: pyscf.scf.hf.SCF, cell: pyscf.pbc.gto.cell.Cell, a: Incomplete = ...) -> tuple[_Array, _Array]: ...
