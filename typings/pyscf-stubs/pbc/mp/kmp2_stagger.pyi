# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.mp.mp2
import pyscf.pbc.mp.kmp2
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.parameters import LARGE_DENOM as LARGE_DENOM
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.pbc import df as df
from pyscf.pbc import dft as dft
from pyscf.pbc import scf as scf
from pyscf.pbc.scf.khf import get_occ as get_occ
from pyscf.pbc.mp import kmp2 as kmp2
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx
from pyscf.pbc.mp.kmp2 import _add_padding as _add_padding
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.pbc.lib.kpts_helper import unique as unique
from pyscf.pbc.lib.kpts_helper import round_to_fbz as round_to_fbz
from pyscf.pbc.tools.pbc import get_monkhorst_pack_size as get_monkhorst_pack_size
from pyscf.pbc.df.df import CDERIArray as CDERIArray

_Array: TypeAlias = NDArray[Any]

def kernel(mp: pyscf.mp.mp2.MP2Base, mo_energy: list[Any], mo_coeff: list[Any], verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def _init_mp_df_eris_stagger(mp: pyscf.mp.mp2.MP2Base) -> _Array: ...

class KMP2_stagger(pyscf.pbc.mp.kmp2.KMP2):
    kpts_idx_occ: Incomplete
    kpts_idx_vir: Incomplete
    nkpts_ov: Incomplete
    kpts_occ: Incomplete
    kpts_vir: Incomplete
    nkpts: Incomplete
    with_df_ints: Incomplete
    mo_occ: Incomplete
    mo_coeff: Incomplete
    mo_energy: Incomplete
    kpts: Incomplete
    flag_submesh: Incomplete
    _nmo: Incomplete
    _nocc: Incomplete
    stdout: Incomplete
    cell: Incomplete
    e_hf: float | None
    def __init__(self, mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., flag_submesh: bool = ...) -> None: ...
    def dump_flags(self) -> Self: ...
    def kernel(self) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
