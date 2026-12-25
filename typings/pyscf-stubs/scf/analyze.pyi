# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf.lib import logger as logger

_ArrayLike: TypeAlias = ArrayLike

def mayer_bond_order(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike, s: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def wiberg_bond_order(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike, s: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def _bond_order_matrix(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike, s: Incomplete, method: Incomplete) -> Incomplete: ...
def _dump_bond_order(mol: pyscf.gto.mole.MoleBase, bo: Incomplete, title: Incomplete, verbose: int | pyscf.lib.logger.Logger, threshold: float = ...) -> None: ...
