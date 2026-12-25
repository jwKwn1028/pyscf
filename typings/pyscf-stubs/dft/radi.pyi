# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf.data import radii as radii
from pyscf.data.elements import charge as _charge_elements_proton
from pyscf.data.elements import _std_symbol_without_ghost as _std_symbol_without_ghost

_Array: TypeAlias = NDArray[Any]

elements_proton = _charge_elements_proton
BRAGG_RADII: Incomplete
COVALENT_RADII: Incomplete
ATOM_SPECIFIC_TREUTLER_GRIDS: bool
SG1RADII: _Array
def murray(n: Incomplete, *args: Any, **kwargs: Any) -> Incomplete: ...
def becke(n: Incomplete, charge: Incomplete, *args: Any, **kwargs: Any) -> tuple[_Array, _Array]: ...
def delley(n: Incomplete, *args: Any, **kwargs: Any) -> tuple[_Array, _Array]: ...
gauss_legendre = delley
def mura_knowles(n: Incomplete, charge: Incomplete = ..., *args: Any, **kwargs: Any) -> tuple[_Array, _Array]: ...
def gauss_chebyshev(n: Incomplete, *args: Any, **kwargs: Any) -> tuple[_Array, _Array]: ...
_treutler_ahlrichs_xi: Incomplete
def treutler_ahlrichs(n: Incomplete, chg: Incomplete, *args: Any, **kwargs: Any) -> tuple[_Array, _Array]: ...
treutler = treutler_ahlrichs
def _atomic_radii_charges(mol: pyscf.gto.mole.MoleBase) -> list[Any]: ...
def becke_atomic_radii_adjust(mol: pyscf.gto.mole.MoleBase, atomic_radii: Incomplete) -> Incomplete: ...
def treutler_atomic_radii_adjust(mol: pyscf.gto.mole.MoleBase, atomic_radii: Incomplete) -> Incomplete: ...
