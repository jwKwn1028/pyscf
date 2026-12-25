# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import pyscf.hessian.rhf
import pyscf.scf.hf

from pyscf.eph import rhf as rhf
from pyscf.eph import uhf as uhf
from pyscf.eph import rks as rks
from pyscf.eph import uks as uks
from pyscf import scf as scf
from pyscf import dft as dft

def EPH(mf: pyscf.scf.hf.SCF, **kwargs: Any) -> pyscf.hessian.rhf.HessianBase: ...
