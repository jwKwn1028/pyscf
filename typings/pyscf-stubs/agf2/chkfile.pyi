# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf.lib import chkfile as _chkfile_chkutil
from pyscf.agf2 import mpi_helper as mpi_helper
from pyscf.agf2.aux_space import GreensFunction as GreensFunction
from pyscf.agf2.aux_space import SelfEnergy as SelfEnergy

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

chkutil = _chkfile_chkutil
def load(chkfile: str | bool, key: Incomplete) -> Incomplete: ...
def load_mol(chkfile: str | bool) -> pyscf.gto.mole.Mole: ...
def load_agf2(chkfile: str | bool) -> tuple[pyscf.gto.mole.Mole, Incomplete]: ...
def dump_agf2(agf2: Incomplete, chkfile: str | bool | None = ..., key: str = ..., gf: Incomplete = ..., se: Incomplete = ..., frozen: int | Sequence[Any] | _Array | None = ..., nmom: Incomplete = ..., mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> Incomplete: ...
