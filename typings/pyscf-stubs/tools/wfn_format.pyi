# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import gto as gto
from pyscf import lib as lib

_ArrayLike: TypeAlias = ArrayLike

TYPE_MAP: Incomplete
def write_mo(fout: Incomplete, mol: pyscf.gto.mole.MoleBase, mo_coeff: _ArrayLike, mo_energy: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
def write_ci(fout: Incomplete, fcivec: _ArrayLike, norb: int, nelec: int | Sequence[int], ncore: int | Sequence[int] = ...) -> None: ...
