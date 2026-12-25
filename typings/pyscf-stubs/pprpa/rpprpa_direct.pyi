# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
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
from pyscf.ao2mo._ao2mo import nr_e2 as nr_e2
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib import logger as logger
from pyscf.lib.misc import StreamObject as StreamObject
from pyscf.lib.misc import current_memory as current_memory
from pyscf.mp.mp2 import get_nocc as get_nocc
from pyscf.mp.mp2 import get_nmo as get_nmo
from pyscf.pbc.df.fft_ao2mo import _format_kpts as _format_kpts
from pyscf.scf.hf import KohnShamDFT as KohnShamDFT

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def diagonalize_pprpa_singlet(nocc: int, mo_energy: _ArrayLike, Lpq: _ArrayLike, mu: float | None = ...) -> tuple[Incomplete, _Array, Incomplete]: ...
def diagonalize_pprpa_triplet(nocc: int, mo_energy: _ArrayLike, Lpq: _ArrayLike, mu: float | None = ...) -> tuple[Incomplete, _Array, Incomplete]: ...
def ij2index(r: int, c: int, row: _ArrayLike, col: _ArrayLike) -> Incomplete: ...
def inner_product(u: _ArrayLike, v: _ArrayLike, oo_dim: int) -> Incomplete: ...
def get_chemical_potential(nocc: int, mo_energy: _ArrayLike) -> Incomplete: ...
def ao2mo(pprpa: Incomplete) -> Incomplete: ...
def pprpa_orthonormalize_eigenvector(multi: str, nocc: int, exci: _ArrayLike, xy: _ArrayLike) -> None: ...
def pprpa_print_direct_eigenvector(pprpa: Incomplete, multi: str, exci0: float, exci: _ArrayLike, xy: _ArrayLike) -> None: ...
def analyze_pprpa_direct(pprpa: Incomplete) -> None: ...
def pprpa_print_a_pair(pprpa: Incomplete, is_pp: bool, p: int, q: int, percentage: float) -> None: ...

class RppRPADirect(pyscf.lib.misc.StreamObject):
    frozen: Incomplete
    mo_occ: Incomplete
    Lpq: Incomplete
    mo_energy: _Array
    nvir: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    xy_t: Incomplete
    exci_t: Incomplete
    xy_s: Incomplete
    exci_s: Incomplete
    xy: Incomplete
    exci: Incomplete
    ec_t: Incomplete
    ec_s: Incomplete
    ec: Incomplete
    mo_energy_act: _Array | None
    nmo_act: Incomplete
    mu: Incomplete
    multi: Incomplete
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
    def kernel(self, multi: Incomplete) -> None: ...
    def get_correlation(self) -> Incomplete: ...
    def energy_tot(self) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_nocc(self) -> Incomplete: ...
    def get_nmo(self) -> Incomplete: ...
    def ao2mo(self) -> Incomplete: ...
    def analyze(self) -> None: ...
