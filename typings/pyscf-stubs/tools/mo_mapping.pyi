# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf import lo as lo

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def mo_map(mol1: Incomplete, mo1: Incomplete, mol2: Incomplete, mo2: Incomplete, base: Incomplete = ..., tol: float = ...) -> tuple[_Array, Incomplete]: ...
def mo_1to1map(s: Incomplete) -> list[Any]: ...
def mo_comps(aolabels_or_baslst: Incomplete, mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, cart: bool = ..., orth_method: str = ...) -> _Array: ...
