# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf.lib.parameters import OUTPUT_DIGITS as OUTPUT_DIGITS
from pyscf.lib.parameters import OUTPUT_COLS as OUTPUT_COLS

_ArrayLike: TypeAlias = ArrayLike

def dump_tri(stdout: Incomplete, c: _ArrayLike, label: Sequence[str] | None = ..., ncol: int = ..., digits: int = ..., start: int = ...) -> None: ...
def dump_rec(stdout: Incomplete, c: _ArrayLike, label: Sequence[str] | None = ..., label2: Sequence[str] | None = ..., ncol: int = ..., digits: int = ..., start: int = ...) -> None: ...
def dump_mo(mol: pyscf.gto.mole.MoleBase, c: _ArrayLike, label: Sequence[str] | None = ..., ncol: Incomplete = ..., digits: Incomplete = ..., start: Incomplete = ...) -> None: ...
