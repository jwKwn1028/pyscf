# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.fci.direct_spin1
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf.fci import cistring as cistring
from pyscf.fci import direct_spin0 as direct_spin0
from pyscf.fci import direct_spin1 as direct_spin1
from pyscf.fci import direct_uhf as direct_uhf
from pyscf.fci import direct_spin0_symm as direct_spin0_symm
from pyscf.fci import direct_spin1_symm as direct_spin1_symm
from pyscf.fci import fci_dhf_slow as fci_dhf_slow
from pyscf.fci import addons as addons
from pyscf.fci import rdm as rdm
from pyscf.fci import spin_op as spin_op
from pyscf.fci.rdm import reorder_rdm as reorder_rdm
from pyscf.fci.spin_op import spin_square as spin_square
from pyscf.fci.direct_spin1 import make_pspace_precond as make_pspace_precond
from pyscf.fci.direct_spin1 import make_diag_precond as make_diag_precond
from pyscf.fci.direct_spin1 import FCIvector as FCIvector
from pyscf.fci import direct_nosym as direct_nosym
from pyscf.fci import selected_ci as selected_ci
from pyscf.fci import selected_ci as _selected_ci_select_ci
from pyscf.fci import selected_ci_spin0 as selected_ci_spin0
from pyscf.fci import selected_ci_symm as selected_ci_symm
from pyscf.fci import selected_ci_spin0_symm as selected_ci_spin0_symm
from pyscf.fci.selected_ci import SelectedCI as SelectedCI
from pyscf.fci.selected_ci import SelectedCI as _SelectedCI_SCI
from pyscf.fci.selected_ci import SCIvector as SCIvector
from pyscf.fci.selected_ci import as_SCIvector as as_SCIvector

_ArrayLike: TypeAlias = ArrayLike

select_ci = _selected_ci_select_ci
SCI = _SelectedCI_SCI
def solver(mol: pyscf.gto.mole.MoleBase | None = ..., singlet: bool = ..., symm: bool | None = ...) -> pyscf.fci.direct_spin1.FCISolver: ...
def FCI(mol_or_mf: pyscf.gto.mole.MoleBase | pyscf.scf.hf.SCF, mo: _ArrayLike | None = ..., singlet: bool = ...) -> pyscf.fci.direct_spin1.FCISolver: ...
