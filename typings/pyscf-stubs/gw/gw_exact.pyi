# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.cc.ccsd
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf import dft as dft
from pyscf.mp.mp2 import get_nocc as get_nocc
from pyscf.mp.mp2 import get_nmo as get_nmo
from pyscf.mp.mp2 import get_frozen_mask as get_frozen_mask
from pyscf.mp.mp2 import _mo_without_core as _mo_without_core
from pyscf.lib.numpy_helper import einsum as einsum

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

BLKMIN: int
MEMORYMIN: int
def kernel(gw: Incomplete, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, td_e: Incomplete, td_xy: Incomplete, eris: Incomplete = ..., orbs: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> tuple[bool, _Array, Incomplete]: ...
def get_sigma_element(gw: Incomplete, omega: float, tdm_p: Incomplete, tdm_q: Incomplete, td_e: Incomplete, eta: float | None = ..., vir_sgn: Incomplete = ...) -> Incomplete: ...
def get_sigma_deriv_element(gw: Incomplete, omega: float, tdm_p: Incomplete, tdm_q: Incomplete, td_e: Incomplete, eta: float | None = ..., vir_sgn: Incomplete = ...) -> Incomplete: ...
def get_g(omega: float, mo_energy: _ArrayLike, mo_occ: _ArrayLike, eta: float) -> Incomplete: ...
def _make_eris_incore(mycc: pyscf.cc.ccsd.CCSDBase, mo_coeff: _ArrayLike | None = ..., ao2mofn: Incomplete = ...) -> Incomplete: ...
def _make_eris_outcore(mycc: pyscf.cc.ccsd.CCSDBase, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...

class GWExact(pyscf.lib.misc.StreamObject):
    eta: float
    linearized: Incomplete
    _keys: set[Any]
    mo_occ: Incomplete
    mo_coeff: Incomplete
    mo_energy: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    frozen: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    _tdscf: Incomplete
    _scf: pyscf.scf.hf.SCF
    mol: Incomplete
    converged: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., tdmf: Incomplete = ...) -> None: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    @property
    def nocc(self) -> Incomplete: ...
    @nocc.setter
    def nocc(self, value: Incomplete) -> None: ...
    @property
    def nmo(self) -> Incomplete: ...
    @nmo.setter
    def nmo(self, value: Incomplete) -> None: ...
    def get_g0(self, omega: float, eta: float | None = ...) -> Incomplete: ...
    def get_g(self, omega: float, eta: float | None = ...) -> Incomplete: ...
    def kernel(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., td_e: Incomplete = ..., td_xy: Incomplete = ..., eris: Incomplete = ..., orbs: Incomplete = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def ao2mo(self, mo_coeff: _ArrayLike | None = ...) -> Incomplete: ...
    def get_nocc(self) -> Incomplete: ...
    def get_nmo(self) -> Incomplete: ...
    def get_frozen_mask(self) -> _Array: ...

class _ChemistsERIs:
    ovvv: Incomplete
    ovov: Incomplete
    ovvo: Incomplete
    oovv: Incomplete
    ovoo: Incomplete
    oooo: Incomplete
    fock: Incomplete
    nocc: Incomplete
    mo_coeff: Incomplete
    mol: Incomplete
    def __init__(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> None: ...
    def _common_init_(self, mycc: pyscf.cc.ccsd.CCSDBase, mo_coeff: _ArrayLike | None = ...) -> Self: ...
