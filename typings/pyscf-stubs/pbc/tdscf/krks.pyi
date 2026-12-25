# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.pbc.tdscf.krhf
import pyscf.tdscf.rhf

from pyscf import lib as lib
from pyscf.pbc import dft as dft
from pyscf.pbc import df as df
from pyscf.pbc.tdscf import krhf as krhf

def _rebuild_df(td: pyscf.tdscf.rhf.TDBase) -> None: ...

class TDA(pyscf.pbc.tdscf.krhf.TDA):
    def kernel(self, x0: Incomplete = ...) -> Incomplete: ...

class TDDFT(pyscf.pbc.tdscf.krhf.TDHF):
    def kernel(self, x0: Incomplete = ...) -> Incomplete: ...
KTDA = TDA
RPA = TDDFT
KTDDFT = TDDFT
