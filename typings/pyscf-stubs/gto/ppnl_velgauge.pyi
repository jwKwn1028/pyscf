# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.gto import ft_ao as ft_ao
from pyscf.pbc.gto.pseudo import pp_int as pp_int
from pyscf.df import incore as incore
from pyscf.gto.mole import ATOM_OF as ATOM_OF

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_gth_pp_nl_velgauge(mol: pyscf.gto.mole.MoleBase, q: _ArrayLike) -> _Array: ...
def get_gth_pp_nl_velgauge_commutator(mol: pyscf.gto.mole.MoleBase, q: _ArrayLike, origin: Incomplete = ...) -> _Array: ...
def _ft_ao_cross(intor: Incomplete, fakemol: Incomplete, mol: pyscf.gto.mole.MoleBase, Gv: Incomplete, q: Incomplete = ..., comp: int = ..., origin: Incomplete = ...) -> Incomplete: ...
def get_gth_pp_velgauge(mol: pyscf.gto.mole.MoleBase, q: Incomplete) -> _Array: ...
def get_gth_pp_loc(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
