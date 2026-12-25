# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.lo.boys

from pyscf.scf import hf as hf
from pyscf.lo import boys as boys

_Array: TypeAlias = NDArray[Any]


class EdmistonRuedenberg(pyscf.lo.boys.OrbitalLocalizer):
    maximize: Incomplete
    def get_jk(self, u: Incomplete = ...) -> tuple[_Array, _Array]: ...
    def gen_g_hop(self, u: Incomplete = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def get_grad(self, u: Incomplete = ...) -> Incomplete: ...
    def cost_function(self, u: Incomplete = ...) -> Incomplete: ...
ER = EdmistonRuedenberg
Edmiston = EdmistonRuedenberg
