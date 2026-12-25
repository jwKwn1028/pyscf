# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf.tools import dump_mat as dump_mat
from pyscf import scf as scf
from pyscf import gto as gto

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(mf: pyscf.scf.hf.SCF, dm: _ArrayLike, aolabels_or_baslst: Incomplete, threshold: float = ..., occ_cutoff: Incomplete = ..., base: int = ..., orth_method: str = ..., s: _ArrayLike | None = ..., canonicalize: bool = ..., freeze_imp: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, int, _Array]: ...
dmet_cas = kernel
guess_cas = kernel
def search_for_degeneracy(e: Incomplete) -> _Array: ...
def symmetrize(mol: pyscf.gto.mole.MoleBase, e: Incomplete, c: Incomplete, s: Incomplete, log: pyscf.lib.logger.Logger) -> Incomplete: ...
