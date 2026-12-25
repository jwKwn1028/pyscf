# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.x2c import x2c as x2c
from pyscf.x2c import sfx2c1e as sfx2c1e
from pyscf.x2c import sfx2c1e_grad as sfx2c1e_grad

def hcore_hess_generator(x2cobj: Incomplete, mol: pyscf.gto.mole.MoleBase | None = ...) -> Incomplete: ...
def gen_sf_hfw(mol: pyscf.gto.mole.MoleBase, approx: str = ...) -> Incomplete: ...
def _get_r2(s0_roots: Incomplete, sa0: Incomplete, s1i: Incomplete, sa1i: Incomplete, s1j: Incomplete, sa1j: Incomplete, s2: Incomplete, sa2: Incomplete, r0_roots: Incomplete) -> Incomplete: ...
