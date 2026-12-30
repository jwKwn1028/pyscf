# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.lib.logger
import pyscf.pbc.dft.kuks
import pyscf.pbc.grad.kukspu
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc.dft import kuks as kuks
from pyscf.dft.rkspu import _set_U as _set_U
from pyscf.pbc.dft.krkspu import _make_minao_lo as _make_minao_lo
from pyscf.lo.iao import reference_mol as reference_mol
from pyscf.data.nist import HARTREE2EV as HARTREE2EV

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_veff(ks: Incomplete, cell: pyscf.pbc.gto.cell.Cell | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
def _add_Vhubbard(vxc: Incomplete, ks: Incomplete, dm: _ArrayLike, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints) -> _Array: ...
def energy_elec(mf: pyscf.scf.hf.SCF, dm_kpts: _ArrayLike | None = ..., h1e_kpts: _ArrayLike | None = ..., vhf: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
def linear_response_u(mf_plus_u: Incomplete, alphalist: Incomplete = ...) -> Incomplete: ...

class KUKSpU(pyscf.pbc.dft.kuks.KUKS):
    alpha: Incomplete
    minao_ref: str
    C_ao_lo: Incomplete
    U_val: Incomplete
    U_idx: Incomplete
    kpt: _Array
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., xc: str = ..., exxdiv: Incomplete = ..., U_idx: Incomplete = ..., U_val: Incomplete = ..., C_ao_lo: Incomplete = ..., minao_ref: Incomplete = ..., **kwargs: Any) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def Gradients(self) -> pyscf.pbc.grad.kukspu.Gradients: ...
    def nuc_grad_method(self) -> pyscf.pbc.grad.kukspu.Gradients: ...
    def get_veff(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
    def energy_elec(self, dm_kpts: _ArrayLike | None = ..., h1e_kpts: _ArrayLike | None = ..., vhf: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def to_hf(self, *args: Any, **kwargs: Any) -> Incomplete: ...
    def eig(self, h_kpts: Incomplete, s_kpts: Incomplete, overwrite: bool = ..., x: Incomplete = ...) -> tuple[_Array, _Array]: ...
    def check_linear_dependency(self, s: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> list[Any]: ...
    def to_khf(self) -> Self: ...
