# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.ao2mo import outcore as outcore

_Array: TypeAlias = NDArray[Any]

libmcscf: Incomplete
def trans_e1_incore(eri_ao: Incomplete, mo: Incomplete, ncore: int | Sequence[int], ncas: int) -> tuple[_Array, _Array, _Array, _Array]: ...
def trans_e1_outcore(mol: pyscf.gto.mole.MoleBase, mo: Incomplete, ncore: int | Sequence[int], ncas: int, erifile: Incomplete, max_memory: float | None = ..., level: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> tuple[_Array, _Array]: ...
def _mem_usage(ncore: int | Sequence[int], ncas: int, nmo: int | Sequence[int]) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def prange(start: Incomplete, end: Incomplete, step: Incomplete) -> Incomplete: ...

class _ERIS:
    papa: Incomplete
    ppaa: Incomplete
    j_pc: Incomplete
    k_pc: Incomplete
    feri: pyscf.lib.misc.H5TmpFile
    vhf_c: Incomplete
    def __init__(self, casscf: Incomplete, mo: Incomplete, method: str = ..., level: Incomplete = ...) -> None: ...
