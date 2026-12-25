# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.cc.ccsd

from pyscf import lib as lib
from pyscf.cc.bccd import bccd_kernel_ as bccd_kernel_

def spatial2spin(tx: Incomplete, orbspin: Incomplete = ...) -> Incomplete: ...
spatial2spinorb = spatial2spin
def spin2spatial(tx: Incomplete, orbspin: Incomplete) -> Incomplete: ...
def convert_to_uccsd(mycc: pyscf.cc.ccsd.CCSDBase) -> Incomplete: ...
def convert_to_gccsd(mycc: pyscf.cc.ccsd.CCSDBase) -> Incomplete: ...
