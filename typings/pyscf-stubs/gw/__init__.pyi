# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.scf.hf

from pyscf.gw import gw_ac as gw_ac
from pyscf.gw import ugw_ac as ugw_ac
from pyscf.gw import gw_cd as gw_cd
from pyscf.gw import gw_exact as gw_exact
from pyscf import scf as scf

_Array: TypeAlias = NDArray[Any]

def GW(mf: pyscf.scf.hf.SCF, freq_int: str = ..., frozen: int | Sequence[Any] | _Array | None = ..., tdmf: Incomplete = ...) -> Incomplete: ...
