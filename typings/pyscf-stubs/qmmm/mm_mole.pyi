# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole

from pyscf import gto as gto
from pyscf.gto.mole import is_au as is_au
from pyscf.data.elements import charge as charge
from pyscf.lib import parameters as _parameters_param

_ArrayLike: TypeAlias = ArrayLike

param = _parameters_param
def create_mm_mol(atoms_or_coords: Incomplete, charges: _ArrayLike | None = ..., radii: _ArrayLike | None = ..., unit: str = ...) -> Mole: ...

class Mole(pyscf.gto.mole.Mole):
    charge_model: str
    atom: Incomplete
    _atom: Incomplete
    def __init__(self, atoms: Incomplete, charges: Incomplete = ..., zeta: Incomplete = ...) -> None: ...
    def get_zetas(self) -> Incomplete: ...
    def _build_symmetry(self, *args: Any, **kwargs: Any) -> Self: ...
