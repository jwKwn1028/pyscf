# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.adc.kadc_fno
import pyscf.pbc.adc.kadc_rhf
import pyscf.scf.hf

from pyscf.pbc import scf as scf
from pyscf.pbc.adc import kadc_rhf as kadc_rhf
from pyscf.pbc.adc import kadc_rhf_ip as kadc_rhf_ip
from pyscf.pbc.adc import kadc_rhf_ea as kadc_rhf_ea
from pyscf.pbc.adc import kadc_fno as kadc_fno

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def KRADC(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ...) -> pyscf.pbc.adc.kadc_rhf.RADC: ...
def KRADC2FNO(mf: pyscf.scf.hf.SCF, frozen: int | Sequence[Any] | _Array | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> pyscf.pbc.adc.kadc_fno.RADC2FNO: ...
