# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.mcscf.casci
import pyscf.gto.mole
import pyscf.mcscf.mc1step
import pyscf.mcscf.ucasci
import pyscf.mcscf.umc1step
import pyscf.scf.hf

from pyscf.mcscf import mc1step as mc1step
from pyscf.mcscf import mc1step_symm as mc1step_symm
from pyscf.mcscf import casci as casci
from pyscf.mcscf import casci_symm as casci_symm
from pyscf.mcscf import addons as addons
from pyscf.mcscf import ucasci as ucasci
from pyscf.mcscf import ucasci as _ucasci_casci_uhf
from pyscf.mcscf import umc1step as umc1step
from pyscf.mcscf import umc1step as _umc1step_mc1step_uhf
from pyscf.mcscf import chkfile as chkfile
from pyscf.mcscf import df as df
from pyscf.mcscf.df import approx_hessian as approx_hessian
from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf import fci as fci
from pyscf import scf as scf
from pyscf import symm as symm
from pyscf.mcscf.addons import RANGE_TYPE as RANGE_TYPE
from pyscf.mcscf.addons import sort_mo as sort_mo
from pyscf.mcscf.addons import select_mo_by_irrep as select_mo_by_irrep
from pyscf.mcscf.addons import caslst_by_irrep as caslst_by_irrep
from pyscf.mcscf.addons import sort_mo_by_irrep as sort_mo_by_irrep
from pyscf.mcscf.addons import make_natural_orbitals as make_natural_orbitals
from pyscf.mcscf.addons import project_init_guess as project_init_guess
from pyscf.mcscf.addons import project_init_guess_old as project_init_guess_old
from pyscf.mcscf.addons import make_rdm1 as make_rdm1
from pyscf.mcscf.addons import make_rdm1s as make_rdm1s
from pyscf.mcscf.addons import get_spin_square as get_spin_square
from pyscf.mcscf.addons import make_spin_casdm1 as make_spin_casdm1
from pyscf.mcscf.addons import make_rdm12 as make_rdm12
from pyscf.mcscf.addons import get_fock as get_fock
from pyscf.mcscf.addons import cas_natorb as cas_natorb
from pyscf.mcscf.addons import map2hf as map2hf
from pyscf.mcscf.addons import spin_square as spin_square
from pyscf.mcscf.addons import StateAverageMCSCFSolver as StateAverageMCSCFSolver
from pyscf.mcscf.addons import state_average as state_average
from pyscf.mcscf.addons import StateAverageFCISolver as StateAverageFCISolver
from pyscf.mcscf.addons import StateAverageMCSCF as StateAverageMCSCF
from pyscf.mcscf.addons import state_average_ as state_average_
from pyscf.mcscf.addons import state_specific_ as state_specific_
from pyscf.mcscf.addons import state_specific_ as _state_specific__state_specific
from pyscf.mcscf.addons import StateSpecificFCISolver as StateSpecificFCISolver
from pyscf.mcscf.addons import StateAverageMixFCISolver_solver_args as StateAverageMixFCISolver_solver_args
from pyscf.mcscf.addons import StateAverageMixFCISolver_state_args as StateAverageMixFCISolver_state_args
from pyscf.mcscf.addons import StateAverageMixFCISolver as StateAverageMixFCISolver
from pyscf.mcscf.addons import state_average_mix as state_average_mix
from pyscf.mcscf.addons import state_average_mix_ as state_average_mix_

_Array: TypeAlias = NDArray[Any]

casci_uhf = _ucasci_casci_uhf
mc1step_uhf = _umc1step_mc1step_uhf
def CASSCF(mf_or_mol: pyscf.scf.hf.SCF | pyscf.gto.mole.MoleBase, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.mcscf.mc1step.CASSCF: ...
RCASSCF = CASSCF
def CASCI(mf_or_mol: pyscf.scf.hf.SCF | pyscf.gto.mole.MoleBase, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ...) -> pyscf.mcscf.casci.CASCI: ...
RCASCI = CASCI
def UCASCI(mf_or_mol: pyscf.scf.hf.SCF | pyscf.gto.mole.MoleBase, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ...) -> pyscf.mcscf.ucasci.UCASCI: ...
def UCASSCF(mf_or_mol: pyscf.scf.hf.SCF | pyscf.gto.mole.MoleBase, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.mcscf.umc1step.UCASSCF: ...
def newton(mc: pyscf.mcscf.casci.CASBase) -> Incomplete: ...
def DFCASSCF(mf_or_mol: pyscf.scf.hf.SCF | pyscf.gto.mole.MoleBase, ncas: int, nelecas: int | Sequence[int], auxbasis: Incomplete = ..., ncore: int | Sequence[int] | None = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.mcscf.mc1step.CASSCF: ...
def DFCASCI(mf_or_mol: pyscf.scf.hf.SCF | pyscf.gto.mole.MoleBase, ncas: int, nelecas: int | Sequence[int], auxbasis: Incomplete = ..., ncore: int | Sequence[int] | None = ...) -> pyscf.mcscf.casci.CASCI: ...
def density_fit(mc: pyscf.mcscf.casci.CASBase, auxbasis: Incomplete = ..., with_df: Incomplete = ...) -> Incomplete: ...
state_specific = _state_specific__state_specific
