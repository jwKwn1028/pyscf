# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

_Array: TypeAlias = NDArray[Any]

def pair_sort_ao_idx(mol: pyscf.gto.mole.MoleBase, four_component: bool = ...) -> _Array: ...
def eigh(mol: pyscf.gto.mole.MoleBase, h: Incomplete, s: Incomplete = ..., iop: Incomplete = ...) -> tuple[Incomplete, _Array]: ...
