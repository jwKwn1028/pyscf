# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.agf2.uagf2
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf.agf2 import ragf2 as ragf2
from pyscf.agf2 import uagf2 as uagf2
from pyscf.agf2 import ragf2_slow as ragf2_slow
from pyscf.agf2 import aux_space as _aux_space_aux
from pyscf.agf2.uagf2 import _make_qmo_eris_incore as _make_qmo_eris_incore

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

aux = _aux_space_aux
def build_se_part(agf2: Incomplete, eri: Incomplete, gf_occ: Incomplete, gf_vir: Incomplete, os_factor: float = ..., ss_factor: float = ...) -> tuple[Incomplete, Incomplete]: ...

class UAGF2(pyscf.agf2.uagf2.UAGF2):
    nmom: Sequence[int]
    def __init__(self, mf: pyscf.scf.hf.SCF, nmom: Incomplete = ..., frozen: int | Sequence[Any] | _Array | None = ..., mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> None: ...
    def build_se(self, eri: Incomplete = ..., gf: Incomplete = ..., os_factor: float | None = ..., ss_factor: float | None = ..., se_prev: Incomplete = ...) -> tuple[Incomplete, Incomplete]: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def run_diis(self, se: Incomplete, diis: Incomplete = ...) -> Incomplete: ...
    def build_se_part(self, eri: Incomplete, gf_occ: Incomplete, gf_vir: Incomplete, os_factor: float = ..., ss_factor: float = ...) -> tuple[Incomplete, Incomplete]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...

class _ChemistsERIs(pyscf.agf2.uagf2._ChemistsERIs):
    ...
