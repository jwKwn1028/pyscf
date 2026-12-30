# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.pbc.dft.gen_grid
import pyscf.pbc.dft.rks
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.pbc.scf.krohf

from pyscf import lib as lib
from pyscf.pbc.scf import krohf as krohf
from pyscf.pbc.dft import rks as rks
from pyscf.pbc.dft import kuks as kuks
from pyscf.pbc.dft.kuks import energy_elec as energy_elec

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_veff(ks: Incomplete, cell: pyscf.pbc.gto.cell.Cell | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...

class KROKS(pyscf.pbc.dft.rks.KohnShamDFT, pyscf.pbc.scf.krohf.KROHF):
    kpt: _Array
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., xc: str = ..., exxdiv: Incomplete = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def to_hf(self) -> Incomplete: ...
    def get_veff(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
    def energy_elec(self, dm_kpts: _ArrayLike | None = ..., h1e_kpts: _ArrayLike | None = ..., vhf: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def get_rho(self, dm: _ArrayLike | None = ..., grids: pyscf.pbc.dft.gen_grid.UniformGrids | pyscf.pbc.dft.gen_grid.BeckeGrids | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
    def to_gpu(self, out: Incomplete = ...) -> Incomplete: ...
    def check_linear_dependency(self, s: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> list[Any]: ...
    def to_khf(self) -> Self: ...
