# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.adc import radc_ao2mo as radc_ao2mo
from pyscf.adc import dfadc as dfadc

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def compute_amplitudes_energy(myadc: Incomplete, eris: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def compute_amplitudes(myadc: Incomplete, eris: Incomplete) -> tuple[tuple[Incomplete, Incomplete], tuple[Incomplete, Incomplete], Incomplete]: ...
def compute_energy(myadc: Incomplete, t2: _ArrayLike, eris: Incomplete) -> Incomplete: ...
def contract_ladder(myadc: Incomplete, t_amp: Incomplete, vvvv: Incomplete) -> _Array: ...
def _create_t2_h5cache() -> Incomplete: ...
