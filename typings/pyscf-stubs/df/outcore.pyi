# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.ao2mo.outcore import _load_from_h5g as _load_from_h5g
from pyscf.df.incore import _eig_decompose as _eig_decompose
from pyscf.df.incore import LINEAR_DEP_THR as LINEAR_DEP_THR
from pyscf.df.addons import make_auxmol as make_auxmol

def cholesky_eri(mol: pyscf.gto.mole.MoleBase, erifile: Incomplete, auxbasis: str = ..., dataname: str = ..., tmpdir: Incomplete = ..., int3c: str = ..., aosym: str = ..., int2c: str = ..., comp: int = ..., max_memory: float = ..., auxmol: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def cholesky_eri_b(mol: pyscf.gto.mole.MoleBase, erifile: Incomplete, auxbasis: str = ..., dataname: str = ..., int3c: str = ..., aosym: str = ..., int2c: str = ..., comp: int = ..., max_memory: float = ..., auxmol: Incomplete = ..., decompose_j2c: str = ..., lindep: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def general(mol: pyscf.gto.mole.MoleBase, mo_coeffs: Incomplete, erifile: Incomplete, auxbasis: str = ..., dataname: str = ..., tmpdir: Incomplete = ..., int3c: str = ..., aosym: str = ..., int2c: str = ..., comp: int = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ..., compact: bool = ...) -> Incomplete: ...
def _guess_shell_ranges(mol: pyscf.gto.mole.MoleBase, buflen: Incomplete, aosym: Incomplete, start: Incomplete = ..., stop: Incomplete = ...) -> list[Any]: ...
def _create_h5file(erifile: Incomplete, dataname: Incomplete) -> pyscf.lib.misc.H5FileWrap: ...
