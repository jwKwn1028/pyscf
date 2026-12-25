# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import numpy as np
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.pbc.dft.gen_grid
import pyscf.pbc.grad.kuhf
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf import lib as lib
from pyscf.grad import rks as _rks_rks_grad
from pyscf.pbc.grad import kuhf as _kuhf_uhf_grad
from pyscf.dft import numint as numint
from pyscf.pbc import gto as gto

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
uhf_grad = _kuhf_uhf_grad
def get_veff(ks_grad: Incomplete, dm: _ArrayLike | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def get_vxc(ni: Incomplete, cell: pyscf.pbc.gto.cell.Cell, grids: pyscf.pbc.dft.gen_grid.UniformGrids | pyscf.pbc.dft.gen_grid.BeckeGrids, xc_code: str | int | np.integer[Any], dms: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., relativity: int | bool = ..., hermi: int = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...

class Gradients(pyscf.pbc.grad.kuhf.Gradients):
    grid_response: Incomplete
    grids: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def get_stress(self) -> Incomplete: ...
    def get_veff(self, dm: _ArrayLike | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
    def reset(self, cell: pyscf.pbc.gto.cell.Cell | None = ...) -> Self: ...
