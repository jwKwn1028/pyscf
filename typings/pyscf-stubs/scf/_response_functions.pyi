# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.dft.gen_grid
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.scf import hf as hf
from pyscf.scf import rohf as rohf
from pyscf.scf import uhf as uhf
from pyscf.scf import ghf as ghf
from pyscf.scf import dhf as dhf

_ArrayLike: TypeAlias = ArrayLike

def _gen_rhf_response(mf: pyscf.scf.hf.SCF, mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., *, dm0: _ArrayLike | None = ..., singlet: bool | None = ..., hermi: int = ..., max_memory: float | None = ..., with_nlc: bool = ..., grids: pyscf.dft.gen_grid.Grids | None = ...) -> Incomplete: ...
def _gen_uhf_response(mf: pyscf.scf.hf.SCF, mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., *, dm0: _ArrayLike | None = ..., with_j: bool = ..., hermi: int = ..., max_memory: float | None = ..., with_nlc: bool = ..., grids: pyscf.dft.gen_grid.Grids | None = ...) -> Incomplete: ...
def _gen_ghf_response(mf: pyscf.scf.hf.SCF, mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., *, dm0: _ArrayLike | None = ..., with_j: bool = ..., hermi: int = ..., max_memory: float | None = ..., with_nlc: bool = ..., grids: pyscf.dft.gen_grid.Grids | None = ...) -> Incomplete: ...
def _gen_dhf_response(mf: pyscf.scf.hf.SCF, mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., *, dm0: _ArrayLike | None = ..., with_j: bool = ..., hermi: int = ..., max_memory: float | None = ..., with_nlc: bool = ..., grids: pyscf.dft.gen_grid.Grids | None = ...) -> Incomplete: ...
