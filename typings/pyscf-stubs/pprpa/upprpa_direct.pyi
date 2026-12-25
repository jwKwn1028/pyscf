# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf import df as df
from pyscf import dft as dft
from pyscf import pbc as pbc
from pyscf import scf as scf
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib import logger as logger
from pyscf.lib.misc import StreamObject as StreamObject
from pyscf.lib.misc import current_memory as current_memory
from pyscf.mp.ump2 import get_nocc as get_nocc
from pyscf.mp.ump2 import get_nmo as get_nmo
from pyscf.pbc.df.fft_ao2mo import _format_kpts as _format_kpts
from pyscf.ao2mo._ao2mo import nr_e2 as nr_e2
from pyscf.scf.hf import KohnShamDFT as KohnShamDFT
from pyscf.pprpa.rpprpa_direct import inner_product as inner_product
from pyscf.pprpa.rpprpa_direct import ij2index as ij2index
from pyscf.pprpa.rpprpa_direct import pprpa_orthonormalize_eigenvector as pprpa_orthonormalize_eigenvector
from pyscf.pprpa.rpprpa_direct import pprpa_print_a_pair as pprpa_print_a_pair
from pyscf.pprpa.rpprpa_direct import diagonalize_pprpa_triplet as diagonalize_pprpa_triplet

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def upprpa_orthonormalize_eigenvector(subspace: str, nocc: int | Sequence[int], exci: _ArrayLike, xy: _ArrayLike) -> None: ...
def get_chemical_potential(nocc: int | Sequence[int], mo_energy: _ArrayLike) -> Incomplete: ...
def ao2mo(pprpa: Incomplete) -> list[Any] | Any: ...
def diagonalize_pprpa_subspace_same_spin(nocc: int | Sequence[int], mo_energy: _ArrayLike, Lpq: Incomplete, mu: Incomplete = ...) -> tuple[Incomplete, _Array, Incomplete]: ...
def diagonalize_pprpa_subspace_diff_spin(nocc: Sequence[int], mo_energy: _ArrayLike, Lpq: Incomplete, mu: float | None = ...) -> tuple[Incomplete, _Array, Incomplete]: ...
def pprpa_print_direct_eigenvector(pprpa: Incomplete, subspace: str, nocc: int | Sequence[int], nvir: int, nocc_fro: Incomplete, thresh: float, hh_state: int, pp_state: int, exci0: float, exci: _ArrayLike, xy: _ArrayLike) -> None: ...
def analyze_pprpa_direct(pprpa: Incomplete) -> None: ...

class UppRPADirect(pyscf.lib.misc.StreamObject):
    frozen: Incomplete
    mo_occ: Incomplete
    Lpq: list[Any] | None
    mo_energy: _Array
    nvir: tuple[Incomplete, Incomplete] | None
    _nmo: Incomplete
    _nocc: Incomplete
    xy: list[Any]
    exci: list[Any]
    ec: list[Any]
    subspace: Incomplete
    mo_energy_act: tuple[Incomplete, Incomplete] | None
    nmo_act: tuple[Incomplete, Incomplete] | None
    mu: Incomplete
    auxbasis: Incomplete
    print_thresh: Incomplete
    nelec: str
    pp_state: Incomplete
    hh_state: Incomplete
    nvir_act: Incomplete
    nocc_act: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    _scf: pyscf.scf.hf.SCF
    mol: pyscf.gto.mole.MoleBase
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, nocc_act: Incomplete = ..., nvir_act: Incomplete = ..., hh_state: Incomplete = ..., pp_state: Incomplete = ..., nelec: str = ..., print_thresh: Incomplete = ..., auxbasis: Incomplete = ...) -> None: ...
    @property
    def nocc(self) -> Incomplete: ...
    @nocc.setter
    def nocc(self, value: Incomplete) -> None: ...
    @property
    def nmo(self) -> Incomplete: ...
    @nmo.setter
    def nmo(self, value: Incomplete) -> None: ...
    def check_parameter(self) -> None: ...
    def dump_flags(self) -> None: ...
    def check_memory(self) -> None: ...
    def kernel(self, subspace: Incomplete = ...) -> None: ...
    def get_correlation(self) -> Incomplete: ...
    def energy_tot(self) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_nocc(self) -> Incomplete: ...
    def get_nmo(self) -> Incomplete: ...
    def ao2mo(self) -> list[Any] | Any: ...
    def analyze(self) -> None: ...
