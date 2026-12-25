# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.pbc.x2c.sfx2c1e
import pyscf.scf.hf
import pyscf.x2c.x2c

from pyscf import lib as lib
from pyscf.gto import mole as mole
from pyscf.lib import logger as logger
from pyscf.x2c import x2c as x2c
from pyscf.pbc import gto as _gto_pbcgto
from pyscf.pbc import tools as tools
from pyscf.pbc.df import aft as aft
from pyscf.pbc.df import aft_jk as aft_jk
from pyscf.pbc.df import ft_ao as ft_ao
from pyscf.pbc.df import gdf_builder as gdf_builder
from pyscf.pbc.scf import ghf as ghf
from pyscf.pbc.scf import khf as khf
from pyscf.pbc.scf import kghf as kghf
from pyscf.pbc.x2c import sfx2c1e as sfx2c1e
from pyscf.pbc.lib.kpts_helper import is_zero as is_zero

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

pbcgto = _gto_pbcgto
def x2c1e_gscf(mf: pyscf.scf.hf.SCF) -> pyscf.scf.hf.SCF: ...
def get_1c_pvxp(cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def get_pbc_pvxp(mydf: Incomplete, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
def _block_diag(mat: Incomplete) -> _Array: ...
def _sigma_dot(mat: Incomplete) -> _Array: ...

class X2C1E_GSCF(pyscf.x2c.x2c._X2C_SCF):
    _keys: set[Any]
    with_x2c: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def get_hcore(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpt: _ArrayLike | None = ...) -> Incomplete: ...
    def undo_x2c(self) -> Incomplete: ...
    def to_gpu(self) -> Incomplete: ...

class SpinOrbitalX2C1EHelper(pyscf.pbc.x2c.sfx2c1e.PBCX2CHelper):
    _keys: set[Any]
    def get_hcore(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
