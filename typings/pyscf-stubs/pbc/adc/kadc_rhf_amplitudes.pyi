# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import ao2mo as ao2mo
from pyscf.adc import radc_ao2mo as radc_ao2mo
from pyscf import lib as lib
from pyscf.pbc import scf as scf
from pyscf.pbc import df as df
from pyscf.pbc import mp as mp
from pyscf.lib import logger as logger
from pyscf.pbc.adc import kadc_ao2mo as kadc_ao2mo
from pyscf.pbc.adc import dfadc as dfadc
from pyscf.pbc.mp.kmp2 import get_nocc as get_nocc
from pyscf.pbc.mp.kmp2 import get_nmo as get_nmo
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx
from pyscf.pbc.mp.kmp2 import _padding_k_idx as _padding_k_idx
from pyscf.pbc.mp.kmp2 import padded_mo_coeff as padded_mo_coeff
from pyscf.pbc.mp.kmp2 import get_frozen_mask as get_frozen_mask
from pyscf.pbc.mp.kmp2 import _add_padding as _add_padding
from pyscf.pbc.cc.kccsd_rhf import _get_epq as _get_epq
from pyscf.pbc.cc.kccsd_t_rhf import _get_epqr as _get_epqr
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.lib.parameters import LOOSE_ZERO_TOL as LOOSE_ZERO_TOL
from pyscf.lib.parameters import LARGE_DENOM as LARGE_DENOM
from pyscf.pbc import tools as tools

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def _batch_contract(script: Incomplete, a: Incomplete, a_indices: Incomplete, b: Incomplete, b_indices: Incomplete, out: _Array, buffer: Incomplete, alpha: Incomplete = ...) -> Incomplete: ...
def _amplitude_storage(myadc: Incomplete, dtype: Incomplete) -> tuple[Incomplete, Incomplete]: ...
def compute_amplitudes_energy(myadc: Incomplete, eris: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ..., if_corr: bool = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def compute_amplitudes(myadc: Incomplete, eris: Incomplete) -> tuple[tuple[Incomplete, None], tuple[Incomplete, Incomplete], Incomplete]: ...
def compute_energy(myadc: Incomplete, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
def _build_t2_ladder(myadc: Incomplete, t2_1: Incomplete, eris: Incomplete, out: _Array, kconserv: _ArrayLike) -> None: ...
