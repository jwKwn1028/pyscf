# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.pbc.gto.cell import _split_basis as _split_basis
from pyscf.pbc.df import incore as incore

_ArrayLike: TypeAlias = ArrayLike

def ecp_int(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., intor: str = ...) -> Incomplete: ...
