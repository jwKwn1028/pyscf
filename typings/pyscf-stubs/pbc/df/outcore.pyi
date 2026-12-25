# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Sequence
from _typeshed import Incomplete
import pyscf.lib.logger
import pyscf.pbc.gto.cell

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.ao2mo.outcore import balance_segs as balance_segs
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.pbc.lib.kpts_helper import unique as unique
from pyscf.pbc.lib.kpts_helper import KPT_DIFF_TOL as KPT_DIFF_TOL
from pyscf.pbc.df.incore import wrap_int3c as wrap_int3c
from pyscf.pbc.df.incore import make_auxcell as make_auxcell

gamma_point = _is_zero_gamma_point
libpbc: Incomplete
def aux_e1(cell: pyscf.pbc.gto.cell.Cell, auxcell_or_auxbasis: Incomplete, erifile: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., kptij_lst: Incomplete = ..., dataname: str = ..., shls_slice: Sequence[int] | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def _aux_e2(cell: pyscf.pbc.gto.cell.Cell, auxcell_or_auxbasis: Incomplete, erifile: Incomplete, intor: str = ..., aosym: str = ..., comp: int | None = ..., kptij_lst: Incomplete = ..., dataname: str = ..., shls_slice: Sequence[int] | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
