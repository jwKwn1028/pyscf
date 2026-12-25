# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.diis
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

DEBUG: bool
def get_err_vec_orig(s: Incomplete, d: Incomplete, f: Incomplete) -> Incomplete: ...
def get_err_vec_orth(s: Incomplete, d: Incomplete, f: Incomplete, Corth: Incomplete) -> Incomplete: ...
def get_err_vec(s: Incomplete, d: Incomplete, f: Incomplete, Corth: Incomplete = ...) -> Incomplete: ...
def ediis_minimize(es: Incomplete, ds: Incomplete, fs: Incomplete) -> tuple[Incomplete, Incomplete]: ...
def adiis_minimize(ds: Incomplete, fs: Incomplete, idnewest: Incomplete) -> tuple[Incomplete, Incomplete]: ...

class CDIIS(pyscf.lib.diis.DIIS):
    damp: Incomplete
    Corth: Incomplete
    rollback: Incomplete
    _bookkeep: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF | None = ..., filename: Incomplete = ..., Corth: Incomplete = ...) -> None: ...
    def update(self, s: Incomplete, d: Incomplete, f: Incomplete, *args: Any, **kwargs: Any) -> Incomplete: ...
    def get_num_vec(self) -> Incomplete: ...

class EDIIS(pyscf.lib.diis.DIIS):
    _head: Incomplete
    def update(self, s: Incomplete, d: Incomplete, f: Incomplete, mf: pyscf.scf.hf.SCF, h1e: _ArrayLike, vhf: _ArrayLike, *args: Any, **kwargs: Any) -> _Array: ...

class ADIIS(pyscf.lib.diis.DIIS):
    _head: Incomplete
    def update(self, s: Incomplete, d: Incomplete, f: Incomplete, mf: pyscf.scf.hf.SCF, h1e: _ArrayLike, vhf: _ArrayLike, *args: Any, **kwargs: Any) -> _Array: ...
SCFDIIS = CDIIS
SCF_DIIS = CDIIS
DIIS = CDIIS
