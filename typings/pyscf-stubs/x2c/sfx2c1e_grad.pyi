# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.x2c import x2c as x2c
from pyscf.x2c import sfx2c1e as sfx2c1e

_Array: TypeAlias = NDArray[Any]

def hcore_grad_generator(x2cobj: Incomplete, mol: pyscf.gto.mole.MoleBase | None = ...) -> Incomplete: ...
def gen_sf_hfw(mol: pyscf.gto.mole.MoleBase, approx: str = ...) -> Incomplete: ...
def _get_h0_s0(mol: pyscf.gto.mole.MoleBase) -> tuple[_Array, _Array]: ...
def _gen_h1_s1(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
def _gen_first_order_quantities(mol: pyscf.gto.mole.MoleBase, e0: Incomplete, c0: Incomplete, x0: Incomplete, approx: str = ...) -> Incomplete: ...
def _get_r1(s0_roots: Incomplete, s_nesc0: Incomplete, s1: Incomplete, s_nesc1: Incomplete, r0_roots: Incomplete) -> Incomplete: ...
