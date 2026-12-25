# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.gto import moleintor as moleintor
from pyscf.data.elements import ELEMENTS as ELEMENTS

_Array: TypeAlias = NDArray[Any]

libecp: Incomplete
def type1_by_shell(mol: pyscf.gto.mole.MoleBase, shls: Incomplete, cart: bool = ...) -> _Array: ...
def type2_by_shell(mol: pyscf.gto.mole.MoleBase, shls: Incomplete, cart: bool = ...) -> _Array: ...
AS_ECPBAS_OFFSET: int
AS_NECPBAS: int
def so_by_shell(mol: pyscf.gto.mole.MoleBase, shls: Incomplete) -> _Array: ...
def core_configuration(nelec_core: Incomplete, atom_symbol: Incomplete = ...) -> list[Any]: ...
