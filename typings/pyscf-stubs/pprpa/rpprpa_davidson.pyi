# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.misc
import pyscf.scf.hf

from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib import logger as logger
from pyscf.lib.misc import StreamObject as StreamObject
from pyscf.mp.mp2 import get_nocc as get_nocc
from pyscf.mp.mp2 import get_nmo as get_nmo
from pyscf.pprpa.rpprpa_direct import ao2mo as ao2mo
from pyscf.pprpa.rpprpa_direct import inner_product as inner_product
from pyscf.pprpa.rpprpa_direct import ij2index as ij2index
from pyscf.pprpa.rpprpa_direct import get_chemical_potential as get_chemical_potential
from pyscf.pprpa.rpprpa_direct import pprpa_orthonormalize_eigenvector as pprpa_orthonormalize_eigenvector
from pyscf.pprpa.rpprpa_direct import pprpa_print_a_pair as pprpa_print_a_pair

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def kernel(pprpa: Incomplete) -> None: ...
def pprpa_get_trial_vector(pprpa: Incomplete, ntri: int) -> tuple[_Array, _Array]: ...
def pprpa_contraction(pprpa: Incomplete, tri_vec: _ArrayLike) -> _Array: ...
def pprpa_expand_space(pprpa: Incomplete, first_state: int, tri_vec: _ArrayLike, tri_vec_sig: _ArrayLike, mv_prod: _ArrayLike, v_tri: _ArrayLike) -> tuple[bool, Incomplete]: ...
def pprpa_davidson_print_eigenvector(pprpa: Incomplete, multi: str, exci0: float, exci: _ArrayLike, xy: _ArrayLike) -> None: ...
def analyze_pprpa_davidson(pprpa: Incomplete) -> None: ...

class RppRPADavidson(pyscf.lib.misc.StreamObject):
    frozen: Incomplete
    mo_occ: Incomplete
    Lpa: _Array | None
    Lpi: _Array | None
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
    full_dim: Incomplete
    vv_dim: Incomplete
    oo_dim: Incomplete
    mo_energy_act: _Array | None
    nmo_act: Incomplete
    mu: Incomplete
    is_singlet: Incomplete
    multi: Incomplete
    auxbasis: Incomplete
    print_thresh: Incomplete
    residue_thresh: Incomplete
    max_iter: Incomplete
    max_vec: Incomplete
    nroot: Incomplete
    channel: str
    nvir_act: Incomplete
    nocc_act: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    _scf: pyscf.scf.hf.SCF
    mol: pyscf.gto.mole.MoleBase
    _keys: set[Any]
    def __init__(self, mf: pyscf.scf.hf.SCF, nocc_act: Incomplete = ..., nvir_act: Incomplete = ..., channel: str = ..., nroot: Incomplete = ..., max_vec: Incomplete = ..., max_iter: Incomplete = ..., residue_thresh: Incomplete = ..., print_thresh: Incomplete = ..., auxbasis: Incomplete = ...) -> None: ...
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
    def get_nocc(self) -> Incomplete: ...
    def get_nmo(self) -> Incomplete: ...
    def analyze(self) -> None: ...
    def ao2mo(self) -> Incomplete: ...
