# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib

_ArrayLike: TypeAlias = ArrayLike

def _get_jk_kshift(mf: pyscf.scf.hf.SCF, dm_kpts: _ArrayLike, hermi: int, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kshift: int, with_j: bool = ..., with_k: bool = ..., omega: float | None = ...) -> tuple[Incomplete, Incomplete]: ...
def _get_jk(mf: pyscf.scf.hf.SCF, cell: pyscf.pbc.gto.cell.Cell, dm1: Incomplete, hermi: int, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kshift: int, with_j: bool = ..., with_k: bool = ..., omega: float | None = ...) -> tuple[Incomplete, Incomplete]: ...
def _get_j(mf: pyscf.scf.hf.SCF, cell: pyscf.pbc.gto.cell.Cell, dm1: Incomplete, hermi: int, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kshift: int, omega: float | None = ...) -> Incomplete: ...
def _get_k(mf: pyscf.scf.hf.SCF, cell: pyscf.pbc.gto.cell.Cell, dm1: Incomplete, hermi: int, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kshift: int, omega: float | None = ...) -> Incomplete: ...
