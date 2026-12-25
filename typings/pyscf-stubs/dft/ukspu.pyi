# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.dft.numint
import pyscf.dft.uks
import pyscf.grad.ukspu
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.data.nist import HARTREE2EV as HARTREE2EV
from pyscf.dft import uks as uks
from pyscf.dft.rkspu import _set_U as _set_U
from pyscf.dft.rkspu import _make_minao_lo as _make_minao_lo
from pyscf.lo.iao import reference_mol as reference_mol

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_veff(ks: Incomplete, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ...) -> Incomplete: ...
def energy_elec(mf: pyscf.scf.hf.SCF, dm: _ArrayLike | None = ..., h1e: _ArrayLike | None = ..., vhf: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
def linear_response_u(mf_plus_u: Incomplete, alphalist: Incomplete = ...) -> Incomplete: ...

class UKSpU(pyscf.dft.uks.UKS):
    alpha: Incomplete
    minao_ref: str
    C_ao_lo: Incomplete
    U_val: Incomplete
    U_idx: Incomplete
    _numint: pyscf.dft.numint.NumInt
    def __init__(self, mol: pyscf.gto.mole.MoleBase, xc: str = ..., U_idx: Incomplete = ..., U_val: Incomplete = ..., C_ao_lo: Incomplete = ..., minao_ref: Incomplete = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def Gradients(self) -> pyscf.grad.ukspu.Gradients: ...
    def nuc_grad_method(self) -> pyscf.grad.ukspu.Gradients: ...
    def get_veff(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ...) -> Incomplete: ...
    def energy_elec(self, dm: _ArrayLike | None = ..., h1e: _ArrayLike | None = ..., vhf: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def to_hf(self, *args: Any, **kwargs: Any) -> Incomplete: ...
    def get_grad(self, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, fock: _ArrayLike | None = ...) -> _Array: ...
    def build(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def check_linear_dependency(self, s: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
    def from_chk(self, chkfile: str | bool | None = ..., project: Incomplete = ...) -> _Array: ...
