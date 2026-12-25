# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf import scf as scf
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]

THRESHOLD: float
MINAO: str
WITH_IAO: bool
OPENSHELL_OPTION: int
CANONICALIZE: bool
def kernel(mf: pyscf.scf.hf.SCF, aolabels: Incomplete, threshold: float = ..., minao: str = ..., with_iao: bool = ..., openshell_option: int = ..., canonicalize: bool = ..., ncore: int = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def _kernel(avas_obj: Incomplete) -> tuple[Incomplete, Incomplete, _Array, _Array, _Array]: ...
avas = kernel

class AVAS(pyscf.lib.misc.StreamObject):
    vir_weights: Incomplete
    occ_weights: Incomplete
    mo_coeff: Incomplete
    nelecas: Incomplete
    ncas: Incomplete
    stdout: Incomplete
    ncore: Incomplete
    canonicalize: Incomplete
    openshell_option: Incomplete
    with_iao: Incomplete
    minao: Incomplete
    threshold: Incomplete
    aolabels: Incomplete
    _scf: pyscf.scf.hf.SCF
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, aolabels: Incomplete, threshold: float = ..., minao: Incomplete = ..., with_iao: Incomplete = ..., openshell_option: Incomplete = ..., canonicalize: Incomplete = ..., ncore: int | Sequence[int] = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def kernel(self) -> tuple[Incomplete, Incomplete, Incomplete]: ...
