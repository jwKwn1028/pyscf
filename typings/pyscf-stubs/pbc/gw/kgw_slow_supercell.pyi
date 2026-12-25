# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
import pyscf.gw.gw_slow

from pyscf.gw import gw_slow as gw_slow
from pyscf.lib.numpy_helper import einsum as einsum
from pyscf.gw.gw_slow import kernel as kernel

def corrected_moe(eri: Incomplete, k: int, p: int) -> Incomplete: ...

class IMDS(pyscf.gw.gw_slow.IMDS):
    orb_dims: Incomplete
    td_e: Incomplete
    td_xy: Incomplete
    v: Incomplete
    o: Incomplete
    nocc: Incomplete
    nk: Incomplete
    def __init__(self, td: Incomplete, eri: Incomplete = ...) -> None: ...
    def eri_ov(self, item: Incomplete) -> Incomplete: ...
    def get_rhs(self, p: Incomplete, components: bool = ...) -> Incomplete: ...
    def get_sigma_element(self, omega: float, p: Incomplete, eta: float, vir_sgn: Incomplete = ...) -> Incomplete: ...
    def initial_guess(self, p: Incomplete) -> Incomplete: ...
    @property
    def entire_space(self) -> list[Any]: ...
    def __getitem__(self, item: Incomplete) -> Incomplete: ...

class GW(pyscf.gw.gw_slow.GW):
    base_imds: Incomplete
