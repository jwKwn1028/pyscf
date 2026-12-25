# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf import scf as scf
from pyscf.lo.orth import vec_lowdin as vec_lowdin
from pyscf.data.elements import is_ghost_atom as is_ghost_atom

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def iao(mol: pyscf.gto.mole.MoleBase, orbocc: _ArrayLike, minao: str = ..., kpts: _ArrayLike | None = ..., lindep_threshold: float = ...) -> Incomplete: ...
def reference_mol(mol: pyscf.gto.mole.MoleBase, minao: Incomplete = ...) -> pyscf.gto.mole.MoleBase: ...
def fast_iao_mullikan_pop(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike, iaos: _ArrayLike, verbose: int | pyscf.lib.logger.Logger = ...) -> tuple[Incomplete, _Array]: ...
