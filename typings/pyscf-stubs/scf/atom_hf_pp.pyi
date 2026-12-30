# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.atom_hf
import pyscf.scf.rohf

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf import scf as scf
from pyscf.dft import gen_grid as gen_grid
from pyscf.dft import numint as numint
from pyscf.pbc import gto as _gto_pbcgto
from pyscf.scf import atom_hf as atom_hf
from pyscf.scf import rohf as rohf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbcgto = _gto_pbcgto
def get_pp_loc_part1_rs(mol: pyscf.gto.mole.MoleBase, coords: _ArrayLike) -> Incomplete: ...
def _aux_e2(cell: Incomplete, auxcell: Incomplete, intor: Incomplete, aosym: str = ..., comp: int = ...) -> _Array: ...
def get_pp_loc_part2(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
def get_pp_loc(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
def get_pp_nl(mol: pyscf.gto.mole.MoleBase) -> _Array: ...
def _int_vnl(cell: Incomplete, fakecell: Incomplete, hl_blocks: Incomplete) -> tuple[Incomplete, Incomplete, Incomplete]: ...

class AtomSCFPP(pyscf.scf.atom_hf.AtomSphAverageRHF):
    def get_hcore(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
    def check_linear_dependency(self, s: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...

class AtomHF1ePP(pyscf.scf.rohf.HF1e, AtomSCFPP):
    def get_hcore(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
    def check_linear_dependency(self, s: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
