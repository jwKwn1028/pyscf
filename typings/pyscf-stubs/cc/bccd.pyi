# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.cc.ccsd
import pyscf.lib.logger

from pyscf import lib as lib

_ArrayLike: TypeAlias = ArrayLike

def get_umat_from_t1(t1: _ArrayLike) -> Incomplete: ...
def transform_t1_to_bo(t1: _ArrayLike, umat: Incomplete) -> Incomplete: ...
def transform_t2_to_bo(t2: _ArrayLike, umat: Incomplete, umat_b: Incomplete = ...) -> Incomplete: ...
transform_l1_to_bo = transform_t1_to_bo
transform_l2_to_bo = transform_t2_to_bo
def get_mo_ovlp(mo1: Incomplete, mo2: Incomplete, ovlp: Incomplete) -> Incomplete: ...
def logm(mrot: Incomplete) -> Incomplete: ...
def bccd_kernel_(mycc: pyscf.cc.ccsd.CCSDBase, u: Incomplete = ..., conv_tol_normu: Incomplete = ..., max_cycle: int = ..., diis: Incomplete = ..., canonicalization: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
