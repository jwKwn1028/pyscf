# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.pbc.lib.kpts_helper import VectorSplitter as VectorSplitter
from pyscf.pbc.lib.kpts_helper import VectorComposer as VectorComposer
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx
from pyscf.pbc.cc import kccsd_rhf as kccsd_rhf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def iter_12(cc_or_eom: Incomplete, k: Incomplete) -> Incomplete: ...
def amplitudes_to_vector(cc_or_eom: Incomplete, t1: _ArrayLike, t2: _ArrayLike, kshift: int = ..., kconserv: _ArrayLike | None = ...) -> _Array: ...
def vector_to_amplitudes(cc_or_eom: Incomplete, vec: Incomplete, kshift: int = ...) -> tuple[_Array, _Array]: ...
def vector_size(cc_or_eom: Incomplete, kshift: int = ...) -> Incomplete: ...
