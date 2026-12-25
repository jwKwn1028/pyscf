# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.soscf.ciah

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.soscf.ciah import CIAHOptimizerMixin as CIAHOptimizerMixin
from pyscf.soscf.ciah import expmat as expmat

_Array: TypeAlias = NDArray[Any]


class SubspaceCIAHOptimizerMixin(pyscf.soscf.ciah.CIAHOptimizerMixin):
    rtypes: Incomplete
    norb: int
    def __init__(self, norb: int, rtypes: Incomplete) -> None: ...
    @property
    def pdim(self) -> Incomplete: ...
    @property
    def sdim(self) -> int: ...
    def pack_uniq_var(self, mat: Incomplete) -> _Array: ...
    def unpack_uniq_var(self, v: Incomplete) -> _Array: ...
    def extract_rotation(self, dr: Incomplete, u0: Incomplete = ...) -> _Array: ...
    def update_rotation(self, u0: Incomplete, u1: Incomplete) -> _Array: ...
    def zero_uniq_var(self) -> _Array: ...
