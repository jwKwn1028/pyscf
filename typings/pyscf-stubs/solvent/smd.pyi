# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf
import pyscf.solvent.pcm

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.data import radii as radii
from pyscf.dft.LebedevGrid import LEBEDEV_ORDER as LEBEDEV_ORDER
from pyscf.solvent import pcm as pcm
from pyscf.solvent import _solvent_data as _solvent_data
from pyscf.solvent._attach_solvent import _for_scf as _for_scf
from pyscf.lib import logger as logger
from pyscf import scf as scf
from pyscf.lib.misc import load_library as load_library

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def smd_for_scf(mf: pyscf.scf.hf.SCF, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> pyscf.scf.hf.SCF: ...
hartree2kcal: float
solvent_db: Incomplete
def smd_radii(alpha: Incomplete) -> Incomplete: ...
libsolvent: Incomplete
def get_cds_legacy(smdobj: Incomplete) -> tuple[Incomplete, _Array]: ...

class SMD(pyscf.solvent.pcm.PCM):
    e_cds: float | None
    v_grids_n: Incomplete
    frozen_dm0_for_finite_difference_without_response: Incomplete
    solvent_descriptors: Incomplete
    sasa_ng: int
    max_memory: Incomplete
    verbose: Incomplete
    stdout: Incomplete
    def __init__(self, mol: pyscf.gto.mole.MoleBase, solvent: str = ...) -> None: ...
    def _set_solvent(self, solvent: Incomplete) -> Incomplete: ...
    def build(self, ng: Incomplete = ...) -> Self: ...
    def get_eps_optical(self) -> Incomplete: ...
    @property
    def sol_desc(self) -> None: ...
    @sol_desc.setter
    def sol_desc(self, value: Incomplete) -> None: ...
    @property
    def lebedev_order(self) -> Incomplete: ...
    @lebedev_order.setter
    def lebedev_order(self, value: Incomplete) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def get_cds(self) -> float: ...
    def nuc_grad_method(self, grad_method: Incomplete) -> Incomplete: ...
    def grad(self, dm: _ArrayLike, verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
    def Hessian(self, hess_method: Incomplete) -> Incomplete: ...
    def hess(self, dm: _ArrayLike) -> _Array: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
