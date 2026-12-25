# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf.df import addons as addons
from pyscf.gto.moleintor import getints as getints
from pyscf.df.addons import make_auxmol as _make_auxmol_format_aux_basis

_Array: TypeAlias = NDArray[Any]

MAX_MEMORY: int
LINEAR_DEP_THR: float
format_aux_basis = _make_auxmol_format_aux_basis
def aux_e2(mol: pyscf.gto.mole.MoleBase, auxmol_or_auxbasis: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., out: _Array | None = ..., cintopt: Incomplete = ..., shls_slice: Sequence[int] | None = ...) -> _Array: ...
def aux_e1(mol: pyscf.gto.mole.MoleBase, auxmol_or_auxbasis: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., out: _Array | None = ...) -> _Array: ...
def fill_2c2e(mol: pyscf.gto.mole.MoleBase, auxmol_or_auxbasis: Incomplete, intor: str = ..., comp: int | None = ..., hermi: int = ..., out: _Array | None = ...) -> _Array: ...
def cholesky_eri(mol: pyscf.gto.mole.MoleBase, auxbasis: str = ..., auxmol: Incomplete = ..., int3c: str = ..., aosym: str = ..., int2c: str = ..., comp: int = ..., max_memory: float = ..., decompose_j2c: str = ..., lindep: float = ..., verbose: int | pyscf.lib.logger.Logger = ..., fauxe2: Incomplete = ...) -> _Array: ...
def cholesky_eri_debug(mol: pyscf.gto.mole.MoleBase, auxbasis: str = ..., auxmol: Incomplete = ..., int3c: str = ..., aosym: str = ..., int2c: str = ..., comp: int = ..., verbose: int | pyscf.lib.logger.Logger = ..., fauxe2: Incomplete = ...) -> _Array: ...
def _eig_decompose(dev: Incomplete, j2c: Incomplete, lindep: float = ...) -> _Array: ...
