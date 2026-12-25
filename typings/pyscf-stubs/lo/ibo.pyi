# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lo.pipek

from pyscf.lib import logger as logger
from pyscf.lo import iao as iao
from pyscf.lo import orth as orth
from pyscf.lo import pipek as pipek

_ArrayLike: TypeAlias = ArrayLike

def ibo(mol: pyscf.gto.mole.MoleBase, orbocc: Incomplete, locmethod: str = ..., iaos: _ArrayLike | None = ..., s: _ArrayLike | None = ..., exponent: Incomplete = ..., grad_tol: Incomplete = ..., max_iter: Incomplete = ..., minao: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def ibo_loc(mol: pyscf.gto.mole.MoleBase, orbocc: Incomplete, iaos: _ArrayLike, s: Incomplete, exponent: int, grad_tol: float, max_iter: Incomplete, minao: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def PipekMezey(mol: pyscf.gto.mole.MoleBase, orbocc: Incomplete, iaos: Incomplete, s: Incomplete, exponent: Incomplete, minao: Incomplete = ...) -> pyscf.lo.pipek.PipekMezey: ...
PM = PipekMezey
Pipek = PipekMezey
def shell_str(l: Incomplete, n_cor: Incomplete, n_val: Incomplete) -> str: ...
def MakeAtomInfos() -> tuple[dict[Any, Any], dict[Any, Any], dict[Any, Any]]: ...
def MakeAtomIbOffsets(Atoms: Incomplete) -> tuple[list[Any], dict[Any, Any], dict[Any, Any], dict[Any, Any]]: ...
