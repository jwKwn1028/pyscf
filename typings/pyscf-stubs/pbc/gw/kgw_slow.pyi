# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gw.gw_slow
import pyscf.pbc.gw.kgw_slow_supercell

from pyscf.gw import gw_slow as gw_slow
from pyscf.pbc.gw import kgw_slow_supercell as kgw_slow_supercell
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.lib.numpy_helper import direct_sum as direct_sum
from pyscf.gw.gw_slow import kernel as kernel

_Array: TypeAlias = NDArray[Any]


class IMDS(pyscf.pbc.gw.kgw_slow_supercell.IMDS):
    td_e: Incomplete
    td_xy: Incomplete
    v: Incomplete
    o: Incomplete
    nocc: Incomplete
    nk: Incomplete
    def __init__(self, td: Incomplete, eri: Incomplete = ...) -> None: ...
    def eri_ov(self, item: Incomplete) -> Incomplete: ...
    def construct_tdm(self) -> _Array: ...
    def get_sigma_element(self, omega: float, p: Incomplete, eta: float, vir_sgn: Incomplete = ...) -> Incomplete: ...
    def __getitem__(self, item: Incomplete) -> Incomplete: ...

class GW(pyscf.gw.gw_slow.GW):
    base_imds: Incomplete
