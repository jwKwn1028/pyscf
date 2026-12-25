# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.adc import uadc_ao2mo as uadc_ao2mo
from pyscf.adc import radc_ao2mo as radc_ao2mo
from pyscf.adc import dfadc as dfadc
from pyscf.adc.radc_amplitudes import _create_t2_h5cache as _create_t2_h5cache
from pyscf import scf as scf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def compute_amplitudes_energy(myadc: Incomplete, eris: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def compute_amplitudes(myadc: Incomplete, eris: Incomplete) -> tuple[tuple[Incomplete, Incomplete, Incomplete], tuple[tuple[Incomplete, Incomplete, Incomplete], Incomplete], Incomplete]: ...
def compute_energy(myadc: Incomplete, t1: _ArrayLike, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
def contract_ladder(myadc: Incomplete, t_amp: Incomplete, vvvv_p: Incomplete, prefactor: Incomplete = ..., pack: bool = ...) -> _Array: ...
def contract_ladder_antisym(myadc: Incomplete, t_amp: Incomplete, vvvv_d: Incomplete, pack: bool = ...) -> _Array: ...
