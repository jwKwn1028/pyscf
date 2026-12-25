# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.grad.rhf
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.pbc.tools import pbc as _pbc_pbctools
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero
from pyscf.pbc.dft.gen_grid import UniformGrids as UniformGrids
from pyscf.pbc.gto import pseudo as pseudo
from pyscf.pbc.df.fft import FFTDF as FFTDF
from pyscf.pbc.df import ft_ao as ft_ao
from pyscf.pbc.dft.numint import KNumInt as KNumInt
from pyscf.dft.numint import _contract_rho as _contract_rho
from pyscf.dft.rkspu import _set_U as _set_U
from pyscf.pbc.dft.krkspu import _make_minao_lo as _make_minao_lo
from pyscf.lo.iao import reference_mol as reference_mol
from pyscf.pbc.grad import krks as _krks_krks_grad
from pyscf.pbc.grad.rks_stress import strain_tensor_dispalcement as strain_tensor_dispalcement
from pyscf.pbc.grad.rks_stress import _finite_diff_cells as _finite_diff_cells
from pyscf.pbc.grad.rks_stress import _get_weight_strain_derivatives as _get_weight_strain_derivatives
from pyscf.pbc.grad.rks_stress import _get_coulG_strain_derivatives as _get_coulG_strain_derivatives
from pyscf.pbc.grad.rks_stress import _eval_ao_strain_derivatives as _eval_ao_strain_derivatives
from pyscf.pbc.grad.rks_stress import _get_vpplocG_strain_derivatives as _get_vpplocG_strain_derivatives
from pyscf.pbc.grad.rks_stress import _get_pp_nonloc_strain_derivatives as _get_pp_nonloc_strain_derivatives
from pyscf.pbc.grad.rks_stress import ewald as ewald

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbctools = _pbc_pbctools
krks_grad = _krks_krks_grad
def get_ovlp(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> list[Any]: ...
def get_kin(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> list[Any]: ...
def get_vxc(ks_grad: Incomplete, cell: pyscf.pbc.gto.cell.Cell, dm_kpts: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, with_j: Incomplete = ..., with_nuc: Incomplete = ...) -> _Array: ...
def kernel(mf_grad: pyscf.grad.rhf.GradientsBase) -> Incomplete: ...
def _get_first_order_local_orbitals(cell: pyscf.pbc.gto.cell.Cell, minao_ref: str = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def _hubbard_U_deriv1(mf: pyscf.scf.hf.SCF, dm: _ArrayLike | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
