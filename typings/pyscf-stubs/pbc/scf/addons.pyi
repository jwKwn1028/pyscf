# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.pbc import gto as _gto_pbcgto
from pyscf.lib import logger as logger
from pyscf.scf import addons as _addons_mol_addons
from pyscf.pbc.tools import k2gamma as k2gamma
from pyscf.scf.smearing import SMEARING_METHOD as SMEARING_METHOD
from pyscf.pbc.scf.smearing import smearing as smearing
from pyscf.pbc.scf.smearing import smearing_ as smearing_
from pyscf.pbc.scf.smearing import _get_grad_tril as _get_grad_tril
from pyscf.pbc.scf.smearing import _partition_occ as _partition_occ
from pyscf.pbc.scf.smearing import _SmearingKSCF as _SmearingKSCF

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbcgto = _gto_pbcgto
mol_addons = _addons_mol_addons
def project_mo_nr2nr(cell1: Incomplete, mo1: Incomplete, cell2: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def project_dm_k2k(cell: pyscf.pbc.gto.cell.Cell, dm: _ArrayLike, kpts1: Incomplete, kpts2: Incomplete) -> _Array: ...
def _k2k_projection(kpts1: Incomplete, kpts2: Incomplete, Ls: Incomplete) -> Incomplete: ...
def canonical_occ_(mf: pyscf.scf.hf.SCF, nelec: int | Sequence[int] | None = ...) -> pyscf.scf.hf.SCF: ...
canonical_occ = canonical_occ_
def convert_to_uhf(mf: pyscf.scf.hf.SCF, out: _Array | None = ...) -> Incomplete: ...
def convert_to_rhf(mf: pyscf.scf.hf.SCF, out: _Array | None = ...) -> Incomplete: ...
def convert_to_ghf(mf: pyscf.scf.hf.SCF, out: _Array | None = ...) -> Incomplete: ...
def convert_to_kscf(mf: pyscf.scf.hf.SCF, out: _Array | None = ...) -> Incomplete: ...
convert_to_khf = convert_to_kscf
def mo_energy_with_exxdiv_none(mf: pyscf.scf.hf.SCF, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
def slab_dipole_correction(mf: pyscf.scf.hf.SCF, dir_idx: Incomplete = ..., slab_center: Incomplete = ...) -> pyscf.scf.hf.SCF: ...
