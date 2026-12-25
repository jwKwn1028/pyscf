# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

import pyscf.scf.hf
import pyscf.tdscf.uhf

from pyscf.pbc import scf as scf
from pyscf.pbc.tdscf import rhf as rhf
from pyscf.pbc.tdscf import uhf as uhf
from pyscf.pbc.tdscf import krhf as krhf
from pyscf.pbc.tdscf import kuhf as kuhf
from pyscf.pbc.tdscf import rks as rks
from pyscf.pbc.tdscf import uks as uks
from pyscf.pbc.tdscf import krks as krks
from pyscf.pbc.tdscf import kuks as kuks

def TDHF(mf: pyscf.scf.hf.SCF) -> pyscf.tdscf.uhf.TDHF: ...
def TDA(mf: pyscf.scf.hf.SCF) -> pyscf.tdscf.uhf.TDA: ...
def TDDFT(mf: pyscf.scf.hf.SCF) -> pyscf.tdscf.uhf.TDHF: ...
def KTDHF(mf: pyscf.scf.hf.SCF) -> pyscf.tdscf.uhf.TDHF: ...
def KTDA(mf: pyscf.scf.hf.SCF) -> pyscf.tdscf.uhf.TDA: ...
def KTDDFT(mf: pyscf.scf.hf.SCF) -> pyscf.tdscf.uhf.TDHF: ...
KTD = KTDDFT
