# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def as_pyscf_method(mol: pyscf.gto.mole.MoleBase, scan_function: Incomplete) -> Incomplete: ...
def dump_mol_geometry(mol: pyscf.gto.mole.MoleBase, new_coords: _ArrayLike, log: pyscf.lib.logger.Logger | None = ...) -> None: ...
def symmetrize(mol: pyscf.gto.mole.MoleBase, coords: _ArrayLike) -> _Array: ...
