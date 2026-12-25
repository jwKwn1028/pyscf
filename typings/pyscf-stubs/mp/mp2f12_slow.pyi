# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf.mp import mp2 as mp2
from pyscf.mp import cabs as cabs

_Array: TypeAlias = NDArray[Any]

def find_cabs(mol: pyscf.gto.mole.MoleBase, auxmol: Incomplete, lindep: float = ...) -> tuple[pyscf.gto.mole.Mole, _Array]: ...
def trans(eri: Incomplete, mos: Incomplete) -> Incomplete: ...
def energy_f12(mf: pyscf.scf.hf.SCF, auxmol: Incomplete, zeta: Incomplete) -> Incomplete: ...
