# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.scf.hf

from pyscf.pbc import scf as scf
from pyscf.pbc import dft as dft
from pyscf.pbc import gto as gto
from pyscf.eph.rhf import solve_hmat as solve_hmat
from pyscf.eph.rhf import _freq_mass_weighted_vec as _freq_mass_weighted_vec
from pyscf.lib import logger as logger
from pyscf.lib import parameters as _parameters_param
from pyscf.data.nist import MP_ME as MP_ME

_Array: TypeAlias = NDArray[Any]

param = _parameters_param
def copy_mf(mf: pyscf.scf.hf.SCF, cell: pyscf.pbc.gto.cell.Cell) -> Incomplete: ...
def run_mfs(mf: pyscf.scf.hf.SCF, cells_a: Incomplete, cells_b: Incomplete) -> list[Any]: ...
def gen_cells(cell: pyscf.pbc.gto.cell.Cell, disp: Incomplete) -> tuple[list[Any], list[Any]]: ...
def get_vmat(mf: pyscf.scf.hf.SCF, mfset: Incomplete, disp: Incomplete) -> _Array: ...
def run_hess(mfset: Incomplete, disp: Incomplete) -> Incomplete: ...
def kernel(mf: pyscf.scf.hf.SCF, disp: Incomplete = ..., mo_rep: bool = ...) -> tuple[_Array, Incomplete]: ...
