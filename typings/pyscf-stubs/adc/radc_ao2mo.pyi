# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias

from pyscf import ao2mo as ao2mo
from pyscf import lib as lib
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]

def transform_integrals_incore(myadc: Incomplete) -> Incomplete: ...
def transform_integrals_outcore(myadc: Incomplete) -> Incomplete: ...
def transform_integrals_df(myadc: Incomplete) -> Incomplete: ...
def calculate_chunk_size(myadc: Incomplete) -> int: ...
def unpack_eri_1(eri: Incomplete, norb: int) -> _Array | Any: ...
def unpack_eri_2(eri: Incomplete, norb: int) -> _Array | Any: ...
