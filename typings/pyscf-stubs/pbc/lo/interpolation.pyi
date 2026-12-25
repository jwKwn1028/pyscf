# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.pbc.lo.base import get_kmesh as get_kmesh

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def wannier_interpolation(mf: pyscf.scf.hf.SCF, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, lo_coeff: Incomplete) -> tuple[_Array, Incomplete]: ...
def _wannier_interpolation(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, lo_coeff: Incomplete, mo_coeff: _ArrayLike, mo_energy: _ArrayLike) -> _Array: ...
def get_fock_ks(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, mo_coeff: _ArrayLike, mo_energy: _ArrayLike, lo_coeff: Incomplete) -> _Array: ...
def fourier_interpolate(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, f_ks: Incomplete) -> _Array: ...
def xform_k2R(f_ks: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, Rs: Incomplete, ws: Incomplete) -> _Array: ...
def xform_R2k(f_Rs: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, Rs: Incomplete, ws: Incomplete) -> _Array: ...
def get_WigerSeitz_Rs(a: _ArrayLike, kmesh: Incomplete, search_mesh: Incomplete = ..., tol: float = ..., forPlot: bool = ...) -> tuple[Incomplete, _Array]: ...
