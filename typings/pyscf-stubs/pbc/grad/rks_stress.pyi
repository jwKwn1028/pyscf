# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.grad.rhf
import pyscf.pbc.dft.gen_grid
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.pbc.tools import pbc as _pbc_pbctools
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.dft.gen_grid import UniformGrids as UniformGrids
from pyscf.pbc.gto import pseudo as pseudo
from pyscf.pbc.df.fft import FFTDF as FFTDF
from pyscf.pbc.df import ft_ao as ft_ao
from pyscf.pbc.dft.numint import NumInt as NumInt
from pyscf.dft.numint import _contract_rho as _contract_rho
from pyscf.pbc.grad import rks as _rks_rks_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbctools = _pbc_pbctools
rks_grad = _rks_rks_grad
def strain_tensor_dispalcement(x: Incomplete, y: Incomplete, disp: Incomplete) -> _Array: ...
def _finite_diff_cells(cell: pyscf.pbc.gto.cell.Cell, x: Incomplete, y: Incomplete, disp: Incomplete = ..., precision: float | None = ...) -> tuple[pyscf.pbc.gto.cell.Cell, pyscf.pbc.gto.cell.Cell]: ...
def get_ovlp(cell: pyscf.pbc.gto.cell.Cell) -> list[Any]: ...
def get_kin(cell: pyscf.pbc.gto.cell.Cell) -> list[Any]: ...
def _get_coulG_strain_derivatives(cell: pyscf.pbc.gto.cell.Cell, Gv: Incomplete) -> tuple[_Array, _Array]: ...
def _get_weight_strain_derivatives(cell: pyscf.pbc.gto.cell.Cell, grids: pyscf.pbc.dft.gen_grid.UniformGrids | pyscf.pbc.dft.gen_grid.BeckeGrids) -> tuple[Incomplete, _Array]: ...
def _eval_ao_strain_derivatives(cell: pyscf.pbc.gto.cell.Cell, coords: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., deriv: int = ..., out: _Array | None = ...) -> Incomplete: ...
def get_vxc(ks_grad: Incomplete, cell: pyscf.pbc.gto.cell.Cell, dm: _ArrayLike, with_j: Incomplete = ..., with_nuc: Incomplete = ...) -> _Array: ...
def _get_vpplocG_strain_derivatives(cell: pyscf.pbc.gto.cell.Cell, mesh: Incomplete) -> tuple[_Array, _Array]: ...
def _get_pp_nonloc_strain_derivatives(cell: pyscf.pbc.gto.cell.Cell, mesh: Incomplete, dm_kpts: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def ewald(cell: pyscf.pbc.gto.cell.Cell) -> _Array: ...
def kernel(mf_grad: pyscf.grad.rhf.GradientsBase) -> Incomplete: ...
