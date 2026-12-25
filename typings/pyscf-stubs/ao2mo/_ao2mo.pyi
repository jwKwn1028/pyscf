# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.gto.moleintor import make_cintopt as make_cintopt
from pyscf.gto.moleintor import make_loc as make_loc
from pyscf.gto.moleintor import ascint3 as ascint3
from pyscf.scf import _vhf as _vhf

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libao2mo: Incomplete
def _fpointer(name: Incomplete) -> Incomplete: ...
def nr_e1fill(intor: str, sh_range: Sequence[int], atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, aosym: str = ..., comp: int = ..., ao2mopt: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def nr_e1(eri: _ArrayLike, mo_coeff: _ArrayLike, orbs_slice: Sequence[int], aosym: str = ..., mosym: str = ..., out: _Array | None = ...) -> _Array: ...
def nr_e2(eri: _ArrayLike, mo_coeff: _ArrayLike, orbs_slice: Sequence[int], aosym: str = ..., mosym: str = ..., out: _Array | None = ..., ao_loc: _ArrayLike | None = ...) -> _Array: ...
def r_e1(intor: str, mo_coeff: _ArrayLike, orbs_slice: Sequence[int], sh_range: Sequence[int], atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, tao: _ArrayLike, aosym: str = ..., comp: int = ..., ao2mopt: Incomplete = ..., out: _Array | None = ...) -> _Array: ...
def r_e2(eri: _ArrayLike, mo_coeff: _ArrayLike, orbs_slice: Sequence[int], tao: _ArrayLike, ao_loc: _ArrayLike, aosym: str = ..., out: _Array | None = ...) -> _Array: ...

class AO2MOpt:
    _cintopt: Incomplete
    _intor: Incomplete
    _this: Incomplete
    def __init__(self, mol: pyscf.gto.mole.MoleBase, intor: Incomplete, prescreen: str = ..., qcondname: Incomplete = ...) -> None: ...
