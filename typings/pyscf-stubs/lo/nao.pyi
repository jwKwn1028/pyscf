# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import scf as scf
from pyscf.gto import mole as mole
from pyscf.lo import orth as orth
from pyscf.lib import logger as logger
from pyscf.data import elements as elements

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

AOSHELL: Incomplete
def prenao(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike) -> Incomplete: ...
def nao(mol: pyscf.gto.mole.MoleBase, mf: pyscf.scf.hf.SCF, s: Incomplete = ..., restore: bool = ...) -> Incomplete: ...
def _prenao_sub(mol: pyscf.gto.mole.MoleBase, p: Incomplete, s: Incomplete) -> tuple[_Array, _Array]: ...
def _nao_sub(mol: pyscf.gto.mole.MoleBase, pre_occ: Incomplete, pre_nao: Incomplete, s: Incomplete = ...) -> _Array: ...
def _core_val_ryd_list(mol: pyscf.gto.mole.MoleBase) -> tuple[list[Any], list[Any], list[Any]]: ...
def _cart_averge_wt(l: Incomplete) -> _Array: ...
def _cart_average_mat(mat: Incomplete, l: Incomplete, lst: Incomplete) -> _Array: ...
def _sph_average_mat(mat: Incomplete, l: Incomplete, lst: Incomplete) -> _Array: ...
def set_atom_conf(element: int | str, description: Incomplete) -> None: ...
