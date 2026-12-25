# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.cc.ccsd
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.cc import _ccsd as _ccsd

_ArrayLike: TypeAlias = ArrayLike

def kernel(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def _gen_contract_aaa(t1T: Incomplete, t2T: Incomplete, vooo: Incomplete, fock: _ArrayLike, mo_energy: _ArrayLike, orbsym: _ArrayLike, log: pyscf.lib.logger.Logger) -> Incomplete: ...
def _gen_contract_baa(ts: Incomplete, vooo: Incomplete, fock: _ArrayLike, mo_energy: _ArrayLike, orbsym: _ArrayLike, log: pyscf.lib.logger.Logger) -> Incomplete: ...
def _sort_eri(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, h5tmp: Incomplete, log: pyscf.lib.logger.Logger) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
