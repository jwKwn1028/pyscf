# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import ao2mo as ao2mo
from pyscf.ao2mo import _ao2mo as _ao2mo

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libmcscf: Incomplete
def trans_e1_incore(eri_ao: Incomplete, mo: Incomplete, ncore: int | Sequence[int], ncas: int) -> Incomplete: ...
def trans_e1_outcore(mol: pyscf.gto.mole.MoleBase, mo: Incomplete, ncore: int | Sequence[int], ncas: int, max_memory: float | None = ..., ioblk_size: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
def _trans_aapp_(mo: Incomplete, ncore: int | Sequence[int], ncas: int, fload: Incomplete, ao_loc: _ArrayLike | None = ...) -> tuple[_Array, _Array, _Array, _Array, _Array, _Array]: ...
def _trans_cvcv_(mo: Incomplete, ncore: int | Sequence[int], ncas: int, fload: Incomplete, ao_loc: _ArrayLike | None = ...) -> tuple[_Array, _Array, _Array, _Array, _Array]: ...
def _mem_usage(ncore: int | Sequence[int], ncas: int, nmo: int | Sequence[int]) -> tuple[Incomplete, Incomplete, Incomplete]: ...

class _ERIS:
    vhf_c: tuple[_Array, _Array]
    jkcpp: Incomplete
    jkcPP: Incomplete
    jC_pp: Incomplete
    jc_PP: Incomplete
    aapp: Incomplete
    aaPP: Incomplete
    AApp: Incomplete
    AAPP: Incomplete
    appa: Incomplete
    apPA: Incomplete
    APPA: Incomplete
    Iapcv: Incomplete
    IAPCV: Incomplete
    apCV: Incomplete
    APcv: Incomplete
    Icvcv: Incomplete
    ICVCV: Incomplete
    cvCV: Incomplete
    ncas: Incomplete
    ncore: Incomplete
    def __init__(self, casscf: Incomplete, mo: Incomplete, method: str = ...) -> None: ...
