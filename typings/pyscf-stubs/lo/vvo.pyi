# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf.lo import iao as iao
from pyscf.lo import orth as orth
from pyscf.lo import ibo as ibo

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def vvo(mol: pyscf.gto.mole.MoleBase, orbocc: Incomplete, orbvirt: Incomplete, iaos: _ArrayLike | None = ..., s: _ArrayLike | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
def livvo(mol: pyscf.gto.mole.MoleBase, orbocc: Incomplete, orbvirt: Incomplete, locmethod: str = ..., iaos: _ArrayLike | None = ..., s: _ArrayLike | None = ..., exponent: Incomplete = ..., grad_tol: Incomplete = ..., max_iter: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
