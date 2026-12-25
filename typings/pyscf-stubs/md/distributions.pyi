# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import data as data
from pyscf import md as md

_Array: TypeAlias = NDArray[Any]

def MaxwellBoltzmannVelocity(mol: pyscf.gto.mole.MoleBase, T: float = ..., rng: Incomplete = ...) -> _Array: ...
