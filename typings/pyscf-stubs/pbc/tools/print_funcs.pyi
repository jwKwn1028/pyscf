# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.scf.hf

from pyscf.lib import logger as logger

_ArrayLike: TypeAlias = ArrayLike

def print_mo_energy_occ_kpts(mf: pyscf.scf.hf.SCF, mo_energy_kpts: _ArrayLike, mo_occ_kpts: _ArrayLike, is_uhf: Incomplete) -> None: ...
def print_mo_energy_occ(mf: pyscf.scf.hf.SCF, mo_energy: _ArrayLike, mo_occ: _ArrayLike, is_uhf: Incomplete) -> None: ...
