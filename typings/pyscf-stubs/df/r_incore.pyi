# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import gto as gto
from pyscf.df import incore as incore

_Array: TypeAlias = NDArray[Any]

def aux_e2(mol: pyscf.gto.mole.MoleBase, auxmol: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., hermi: int = ...) -> _Array: ...
def aux_e1(mol: pyscf.gto.mole.MoleBase, auxmol: Incomplete, intor: str = ..., aosym: str = ..., comp: int = ..., hermi: int = ...) -> Incomplete: ...
def cholesky_eri(mol: pyscf.gto.mole.MoleBase, auxbasis: str = ..., auxmol: Incomplete = ..., int3c: str = ..., aosym: str = ..., int2c: str = ..., comp: int = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> _Array: ...
