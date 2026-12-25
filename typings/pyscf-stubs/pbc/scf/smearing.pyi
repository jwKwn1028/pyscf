# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.scf.hf
import pyscf.scf.smearing

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.scf import addons as _addons_mol_addons
from pyscf.pbc import tools as tools
from pyscf.pbc.lib.kpts import KPoints as KPoints

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

mol_addons = _addons_mol_addons
SMEARING_METHOD: Incomplete
def _get_grad_tril(mo_coeff_kpts: _ArrayLike, mo_occ_kpts: _ArrayLike, fock: _ArrayLike) -> _Array: ...
def _partition_occ(mo_occ: _ArrayLike, mo_energy_kpts: _ArrayLike) -> list[Any]: ...
def smearing(mf: pyscf.scf.hf.SCF, sigma: float | None = ..., method: Incomplete = ..., mu0: Incomplete = ..., fix_spin: bool = ...) -> pyscf.scf.hf.SCF: ...
def smearing_(mf: pyscf.scf.hf.SCF, *args: Any, **kwargs: Any) -> pyscf.scf.hf.SCF: ...

class _SmearingKSCF(pyscf.scf.smearing._SmearingSCF):
    entropy: Incomplete
    def get_occ(self, mo_energy_kpts: _ArrayLike | None = ..., mo_coeff_kpts: _ArrayLike | None = ...) -> Incomplete: ...
    def get_grad(self, mo_coeff_kpts: _ArrayLike, mo_occ_kpts: _ArrayLike, fock: _ArrayLike | None = ...) -> Incomplete: ...
