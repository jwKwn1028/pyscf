# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import gto as gto
from pyscf.ao2mo import incore as incore
from pyscf.ao2mo import outcore as outcore
from pyscf.ao2mo import r_outcore as r_outcore
from pyscf.ao2mo import nrr_outcore as nrr_outcore
from pyscf.ao2mo.addons import load as load
from pyscf.ao2mo.addons import restore as restore

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def full(eri_or_mol: Incomplete, mo_coeff: _ArrayLike, erifile: Incomplete = ..., dataname: str = ..., intor: str = ..., *args: Any, **kwargs: Any) -> Incomplete: ...
def general(eri_or_mol: Incomplete, mo_coeffs: Incomplete, erifile: Incomplete = ..., dataname: str = ..., intor: str = ..., *args: Any, **kwargs: Any) -> Incomplete: ...
def kernel(eri_or_mol: Incomplete, mo_coeffs: Incomplete, erifile: Incomplete = ..., dataname: str = ..., intor: str = ..., *args: Any, **kwargs: Any) -> Incomplete: ...
def get_ao_eri(mol: pyscf.gto.mole.MoleBase) -> _Array: ...
get_mo_eri = kernel
