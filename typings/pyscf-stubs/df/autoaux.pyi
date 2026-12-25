# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import gto as gto
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]

F_LAUX: _Array
BETA_BIG: _Array
BETA_SMALL: float
def _primitive_emin_emax(basis: Incomplete) -> tuple[_Array, _Array, _Array]: ...
def _auto_aux_element(Z: Incomplete, basis: Incomplete, ecp_core: Incomplete = ...) -> list[Any]: ...
def autoaux(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
def autoabs(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
