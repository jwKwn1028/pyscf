# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf.pbc import df as df
from pyscf import lib as lib
from pyscf.pbc.gto.cell import get_uniform_grids as _get_uniform_grids_gen_uniform_grids
from pyscf.pbc.dft.numint import eval_ao as eval_ao
from pyscf.pbc import tools as tools
from pyscf.lib import logger as logger
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

gen_uniform_grids = _get_uniform_grids_gen_uniform_grids
def general(cell: pyscf.pbc.gto.cell.Cell, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., compact: bool = ...) -> Incomplete: ...
def get_mo_eri(cell: pyscf.pbc.gto.cell.Cell, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def get_mo_pairs_G(cell: pyscf.pbc.gto.cell.Cell, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., q: Incomplete = ...) -> _Array: ...
def get_mo_pairs_invG(cell: pyscf.pbc.gto.cell.Cell, mo_coeffs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., q: Incomplete = ...) -> _Array: ...
def assemble_eri(cell: pyscf.pbc.gto.cell.Cell, orb_pair_invG1: Incomplete, orb_pair_G2: Incomplete, q: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def get_ao_pairs_G(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def get_ao_eri(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
