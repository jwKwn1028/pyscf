# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf.lib import logger as logger
from pyscf.dft.numint import _dot_ao_dm as _dot_ao_dm

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _grid_ao2mo(mol: pyscf.gto.mole.MoleBase, ao: Incomplete, mo_coeff: _ArrayLike, non0tab: _ArrayLike | None = ..., shls_slice: Sequence[int] | None = ..., ao_loc: _ArrayLike | None = ...) -> _Array: ...
def get_ontop_pair_density(ot: Incomplete, rho: _ArrayLike, ao: _ArrayLike, cascm2: _ArrayLike, mo_cas: _ArrayLike, deriv: int = ..., non0tab: _ArrayLike | None = ...) -> _Array: ...
def density_orbital_derivative(ot: Incomplete, ncore: int, ncas: int, casdm1s: _ArrayLike, cascm2: _ArrayLike, rho: _ArrayLike, mo: _ArrayLike, deriv: int = ..., non0tab: _ArrayLike | None = ...) -> tuple[_Array, _Array]: ...
