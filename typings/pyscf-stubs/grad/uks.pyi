# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import numpy as np
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.dft.gen_grid
import pyscf.grad.uhf
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.grad import rks as _rks_rks_grad
from pyscf.grad import uhf as _uhf_uhf_grad
from pyscf.dft import numint as numint
from pyscf.dft import gen_grid as gen_grid
from pyscf import dft as dft

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rks_grad = _rks_rks_grad
uhf_grad = _uhf_uhf_grad
def get_veff(ks_grad: Incomplete, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> _Array: ...
def get_vxc(ni: Incomplete, mol: pyscf.gto.mole.MoleBase, grids: pyscf.dft.gen_grid.Grids, xc_code: str | int | np.integer[Any], dms: _ArrayLike, relativity: int | bool = ..., hermi: int = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, _Array]: ...
def get_vxc_full_response(ni: Incomplete, mol: pyscf.gto.mole.MoleBase, grids: pyscf.dft.gen_grid.Grids, xc_code: str | int | np.integer[Any], dms: _ArrayLike, relativity: int | bool = ..., hermi: int = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, _Array]: ...

class Gradients(pyscf.grad.uhf.Gradients):
    grid_response: Incomplete
    nlcgrids: Incomplete
    grids: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> Incomplete: ...
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
Grad = Gradients
