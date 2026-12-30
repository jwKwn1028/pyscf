# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.gto.mole import ATOM_OF as ATOM_OF
from pyscf.gto.mole import intor_cross as intor_cross

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_gth_pp(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
def _int_vnl(mol: pyscf.gto.mole.MoleBase, fakemol: Incomplete, hl_blocks: Incomplete, intors: Incomplete, comp: int | None = ...) -> list[Any]: ...
def vpploc_nuc_grad(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike) -> _Array: ...
def vppnl_nuc_grad(mol: pyscf.gto.mole.MoleBase, dm: _ArrayLike) -> _Array: ...
