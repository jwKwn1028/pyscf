# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.cc.ccsd
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.cc.rccsdt import _einsum as _einsum
from pyscf.cc.rccsdt import _unpack_t3_ as _unpack_t3_
from pyscf.cc.rccsdt import setup_tri2block_rhf as setup_tri2block_rhf
from pyscf.cc.rccsdtq import t4_add_ as t4_add_

_libccsdt: Incomplete
def eijkl_division_single_(A: Incomplete, eocc: Incomplete, evir: Incomplete, i: Incomplete, j: Incomplete, k: Incomplete, l: Incomplete, nvir: int) -> Incomplete: ...
def t4_spin_summation_single_inplace_(A: Incomplete, nvir: int, pattern: Incomplete, alpha: Incomplete = ..., beta: Incomplete = ...) -> Incomplete: ...
def kernel(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete = ..., tamps: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> tuple[Incomplete, Incomplete]: ...
