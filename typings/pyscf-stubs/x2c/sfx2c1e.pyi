# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf
import pyscf.x2c.x2c

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.scf import hf as hf
from pyscf.scf import ghf as ghf
from pyscf.x2c import x2c as x2c
from pyscf.data import nist as nist

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def sfx2c1e(mf: pyscf.scf.hf.SCF) -> pyscf.scf.hf.SCF: ...
sfx2c = sfx2c1e
def _atomic_1e_x(mol: pyscf.gto.mole.MoleBase) -> _Array: ...

class SFX2C1E_SCF(pyscf.x2c.x2c._X2C_SCF):
    _keys: set[Any]
    with_x2c: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def undo_x2c(self) -> Incomplete: ...
    def get_hcore(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Incomplete: ...
    def dip_moment(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., unit: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ..., picture_change: bool = ..., **kwargs: Any) -> Incomplete: ...
    def _transfer_attrs_(self, dst: Incomplete) -> Incomplete: ...
    def to_gpu(self) -> Incomplete: ...

class SpinFreeX2CHelper(pyscf.x2c.x2c.X2CHelperBase):
    _keys: set[Any]
    def get_hcore(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Incomplete: ...
    def picture_change(self, even_operator: Incomplete = ..., odd_operator: Incomplete = ...) -> Incomplete: ...
    def get_xmat(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
    def _get_rmat(self, x: Incomplete = ...) -> Incomplete: ...
    def hcore_deriv_generator(self, mol: pyscf.gto.mole.MoleBase | None = ..., deriv: int = ...) -> Incomplete: ...
SpinFreeX2C = SpinFreeX2CHelper
