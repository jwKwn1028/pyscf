# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.agf2.ragf2
import pyscf.agf2.uagf2
import pyscf.scf.hf

from pyscf import scf as scf
from pyscf import lib as lib
from pyscf.agf2 import aux_space as aux_space
from pyscf.agf2 import ragf2 as ragf2
from pyscf.agf2 import uagf2 as uagf2
from pyscf.agf2 import dfragf2 as dfragf2
from pyscf.agf2 import dfuagf2 as dfuagf2
from pyscf.agf2 import ragf2_slow as ragf2_slow
from pyscf.agf2 import uagf2_slow as uagf2_slow
from pyscf.agf2.aux_space import AuxiliarySpace as AuxiliarySpace
from pyscf.agf2.aux_space import GreensFunction as GreensFunction
from pyscf.agf2.aux_space import SelfEnergy as SelfEnergy
from pyscf.agf2 import aux_space as _aux_space_aux

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

aux = _aux_space_aux
def AGF2(mf: pyscf.scf.hf.SCF, nmom: Incomplete = ..., frozen: int | Sequence[Any] | _Array | None = ..., mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.agf2.ragf2.RAGF2: ...
def RAGF2(mf: pyscf.scf.hf.SCF, nmom: Incomplete = ..., frozen: int | Sequence[Any] | _Array | None = ..., mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.agf2.ragf2.RAGF2: ...
def UAGF2(mf: pyscf.scf.hf.SCF, nmom: Incomplete = ..., frozen: int | Sequence[Any] | _Array | None = ..., mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.agf2.uagf2.UAGF2: ...
