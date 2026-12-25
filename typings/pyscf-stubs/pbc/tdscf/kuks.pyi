# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.pbc.tdscf.kuhf

from pyscf import lib as lib
from pyscf.pbc import dft as dft
from pyscf.pbc.tdscf import kuhf as kuhf
from pyscf.pbc.tdscf.krks import _rebuild_df as _rebuild_df

class TDA(pyscf.pbc.tdscf.kuhf.TDA):
    def kernel(self, x0: Incomplete = ...) -> None: ...

class TDDFT(pyscf.pbc.tdscf.kuhf.TDHF):
    def kernel(self, x0: Incomplete = ...) -> None: ...
KTDA = TDA
RPA = TDDFT
KTDDFT = TDDFT
