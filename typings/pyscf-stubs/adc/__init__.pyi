# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.adc.radc
import pyscf.adc.uadc
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.adc import uadc as uadc
from pyscf.adc import radc as radc
from pyscf.adc import radc_amplitudes as radc_amplitudes
from pyscf.adc import uadc_amplitudes as uadc_amplitudes
from pyscf.adc import radc_ip as radc_ip
from pyscf.adc import radc_ip_cvs as radc_ip_cvs
from pyscf.adc import radc_ea as radc_ea
from pyscf.adc import radc_ee as radc_ee
from pyscf.adc import uadc_ip as uadc_ip
from pyscf.adc import uadc_ip_cvs as uadc_ip_cvs
from pyscf.adc import uadc_ea as uadc_ea
from pyscf.adc import uadc_ee as uadc_ee
from pyscf.adc import radc_fno as radc_fno
from pyscf.adc import uadc_fno as uadc_fno

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def ADC(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ..., f_ov: Incomplete = ...) -> Incomplete: ...
def UADC(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ..., f_ov: Incomplete = ...) -> pyscf.adc.uadc.UADC: ...
def RADC(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ...) -> pyscf.adc.radc.RADC: ...
def ADC2FNO(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ..., f_ov: Incomplete = ...) -> Incomplete: ...
