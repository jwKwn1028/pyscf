# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gw.kugw_ac
import pyscf.scf.hf

from pyscf.pbc.gw import krgw_ac as krgw_ac
from pyscf.pbc.gw import kugw_ac as kugw_ac
from pyscf.pbc.gw import krgw_cd as krgw_cd
from pyscf.pbc.gw import krevgw as krevgw
from pyscf.pbc.gw import kuevgw as kuevgw
from pyscf.pbc.gw import krqsgw as krqsgw
from pyscf.pbc.gw import kuqsgw as kuqsgw
from pyscf.pbc import scf as scf

_Array: TypeAlias = NDArray[Any]

def KRGW(mf: pyscf.scf.hf.SCF, freq_int: str = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> Incomplete: ...
def KUGW(mf: pyscf.scf.hf.SCF, freq_int: str = ..., frozen: int | Sequence[Any] | _Array | None = ...) -> pyscf.pbc.gw.kugw_ac.KUGWAC: ...
KGW = KRGW
