# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import numpy as np
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.pbc.dft.gen_grid
import pyscf.pbc.grad.krhf
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf.pbc.grad import krhf as _krhf_rhf_grad
from pyscf.grad import rks as _rks_rks_grad
from pyscf.dft import numint as numint
from pyscf import lib as lib
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _krhf_rhf_grad
rks_grad = _rks_rks_grad
def get_veff(ks_grad: Incomplete, dm: _ArrayLike | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def get_vxc(ni: Incomplete, cell: pyscf.pbc.gto.cell.Cell, grids: pyscf.pbc.dft.gen_grid.UniformGrids | pyscf.pbc.dft.gen_grid.BeckeGrids, xc_code: str | int | np.integer[Any], dms: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints, kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., relativity: int | bool = ..., hermi: int = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...

class Gradients(pyscf.pbc.grad.krhf.Gradients):
    grid_response: Incomplete
    grids: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def reset(self, cell: pyscf.pbc.gto.cell.Cell | None = ...) -> Incomplete: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def get_stress(self) -> Incomplete: ...
    def get_veff(self, dm: _ArrayLike | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
