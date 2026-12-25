# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from pyscf.qmmm import itrf as itrf
from pyscf.qmmm.mm_mole import Mole as Mole
from pyscf.qmmm.mm_mole import create_mm_mol as create_mm_mol
from pyscf import lib as lib
from pyscf import gto as gto
from pyscf import df as df
from pyscf import scf as scf
from pyscf import mcscf as mcscf
from pyscf import grad as grad
from pyscf.lib import logger as logger
from pyscf.qmmm import mm_mole as mm_mole
from pyscf.qmmm.itrf import add_mm_charges as add_mm_charges
from pyscf.qmmm.itrf import add_mm_charges as _add_mm_charges_mm_charge
from pyscf.qmmm.itrf import qmmm_for_scf as qmmm_for_scf
from pyscf.qmmm.itrf import QMMM as QMMM
from pyscf.qmmm.itrf import QMMMSCF as QMMMSCF
from pyscf.qmmm.itrf import QMMMPostSCF as QMMMPostSCF
from pyscf.qmmm.itrf import add_mm_charges_grad as add_mm_charges_grad
from pyscf.qmmm.itrf import add_mm_charges_grad as _add_mm_charges_grad_mm_charge_grad
from pyscf.qmmm.itrf import qmmm_grad_for_scf as qmmm_grad_for_scf
from pyscf.qmmm.itrf import QMMMGrad as QMMMGrad

mm_charge = _add_mm_charges_mm_charge
mm_charge_grad = _add_mm_charges_grad_mm_charge_grad
