# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.agf2.aux_space
import pyscf.agf2.uagf2
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf import df as df
from pyscf.agf2 import uagf2 as uagf2
from pyscf.agf2 import dfragf2 as dfragf2
from pyscf.agf2 import mpi_helper as mpi_helper
from pyscf.agf2 import _agf2 as _agf2
from pyscf.agf2 import aux_space as _aux_space_aux

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

aux = _aux_space_aux
BLKMIN: int
def build_se_part(agf2: Incomplete, eri: Incomplete, gf_occ: Incomplete, gf_vir: Incomplete, os_factor: float = ..., ss_factor: float = ...) -> tuple[pyscf.agf2.aux_space.SelfEnergy, pyscf.agf2.aux_space.SelfEnergy]: ...
def _make_mo_eris_incore(agf2: Incomplete, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
def _make_qmo_eris_incore(agf2: Incomplete, eri: Incomplete, coeffs_a: Incomplete, coeffs_b: Incomplete) -> tuple[tuple[_Array, _Array], tuple[_Array, _Array]]: ...

class DFUAGF2(pyscf.agf2.uagf2.UAGF2):
    allow_lowmem_build: bool
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Incomplete: ...
    @property
    def with_df(self) -> Incomplete: ...
    @with_df.setter
    def with_df(self, value: Incomplete) -> None: ...
    def build_se_part(self, eri: Incomplete, gf_occ: Incomplete, gf_vir: Incomplete, os_factor: float = ..., ss_factor: float = ...) -> tuple[pyscf.agf2.aux_space.SelfEnergy, pyscf.agf2.aux_space.SelfEnergy]: ...
    def get_jk(self, eri: Incomplete, rdm1: _ArrayLike, with_j: bool = ..., with_k: bool = ...) -> tuple[Incomplete, Incomplete]: ...
    def run_diis(self, se: Incomplete, diis: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...

class _ChemistsERIs(pyscf.agf2.uagf2._ChemistsERIs):
    ...
