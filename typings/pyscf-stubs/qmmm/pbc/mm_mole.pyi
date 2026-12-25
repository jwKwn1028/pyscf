# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.qmmm.mm_mole
import pyscf.pbc.dft.gks
import pyscf.pbc.dft.rks
import pyscf.pbc.dft.roks
import pyscf.pbc.dft.uks
import pyscf.pbc.scf.ghf
import pyscf.pbc.scf.hf
import pyscf.pbc.scf.rohf
import pyscf.pbc.scf.uhf

from pyscf import gto as gto
from pyscf import pbc as pbc
from pyscf import qmmm as qmmm
from pyscf.gto.mole import is_au as is_au
from pyscf.data.elements import charge as charge
from pyscf.lib import parameters as _parameters_param
from pyscf.lib import logger as logger
from pyscf import lib as lib

_ArrayLike: TypeAlias = ArrayLike

param = _parameters_param
def create_mm_mol(atoms_or_coords: Incomplete, a: _ArrayLike, charges: _ArrayLike | None = ..., radii: _ArrayLike | None = ..., rcut_ewald: Incomplete = ..., rcut_hcore: Incomplete = ..., unit: str = ...) -> Cell: ...
create_mm_cell = create_mm_mol

class Cell(pyscf.qmmm.mm_mole.Mole, pyscf.pbc.gto.cell.Cell):
    _atm: Incomplete
    rcut_hcore: Incomplete
    rcut_ewald: Incomplete
    atom: Incomplete
    _atom: Incomplete
    pseudo: str | dict[Any, Any] | None
    def __init__(self, atoms: Incomplete, a: Incomplete, rcut_ewald: Incomplete = ..., rcut_hcore: Incomplete = ..., charges: Incomplete = ..., zeta: Incomplete = ...) -> None: ...
    def get_lattice_Ls(self) -> Incomplete: ...
    def get_ewald_params(self, precision: float | None = ..., rcut: float | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_ewald_pot(self, coords1: Incomplete, coords2: Incomplete = ..., charges2: Incomplete = ...) -> Incomplete: ...
    def HF(self, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.hf.SCF: ...
    def RHF(self, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.hf.RHF: ...
    def UHF(self, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.uhf.UHF: ...
    def ROHF(self, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.rohf.ROHF: ...
    def GHF(self, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.ghf.GHF: ...
    def KS(self, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.rks.RKS | pyscf.pbc.dft.uks.UKS: ...
    def RKS(self, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.rks.RKS: ...
    def UKS(self, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.uks.UKS: ...
    def ROKS(self, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.roks.ROKS: ...
    def GKS(self, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.gks.GKS: ...
