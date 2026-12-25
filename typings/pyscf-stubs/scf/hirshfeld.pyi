# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.dft.gen_grid
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import gto as gto
from pyscf import lib as lib
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

CM5_RADII: _Array
CM5_ATOMWISE: _Array
CM5_PAIRWISE: Incomplete
CM5_ALPHA: float
def _spin_summed_dm(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike) -> _Array: ...
def hirshfeld_charges(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike, grids: pyscf.dft.gen_grid.Grids | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
def cm5_charges(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike | None = ..., grids: pyscf.dft.gen_grid.Grids | None = ..., hirshfeld: _ArrayLike | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
