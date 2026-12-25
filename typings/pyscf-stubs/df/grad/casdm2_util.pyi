# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf import gto as gto
from pyscf import lib as lib
from pyscf import scf as scf
from pyscf import df as df
from pyscf import mcscf as mcscf
from pyscf.ao2mo import _ao2mo as _ao2mo
from pyscf.grad.rhf import GradientsBase as GradientsBase
from pyscf.df.grad.rhf import _int3c_wrapper as _int3c_wrapper
from pyscf.ao2mo.outcore import balance_partition as balance_partition
from pyscf.ao2mo.incore import _conc_mos as _conc_mos

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def get_int3c_mo(mol: pyscf.gto.mole.MoleBase, auxmol: Incomplete, mo_coeff: _ArrayLike, compact: bool = ..., max_memory: int | None = ...) -> _Array: ...
def solve_df_rdm2(mc_or_mc_grad: Incomplete, mo_cas: Incomplete = ..., ci: Incomplete = ..., casdm2: Incomplete = ...) -> list[Any]: ...
def solve_df_eri(mc_or_mc_grad: Incomplete, mo_cas: Incomplete = ..., compact: bool = ...) -> Incomplete: ...
def energy_elec_dferi(mc: Incomplete, mo_cas: Incomplete = ..., ci: Incomplete = ..., dfcasdm2: Incomplete = ..., casdm2: Incomplete = ...) -> list[Any]: ...
def gfock_dferi(mc: Incomplete, mo_cas: Incomplete = ..., ci: Incomplete = ..., dfcasdm2: Incomplete = ..., casdm2: Incomplete = ..., max_memory: int | None = ..., ao_basis: bool = ...) -> _Array: ...
def grad_elec_auxresponse_dferi(mc_grad: Incomplete, mo_cas: Incomplete = ..., ci: Incomplete = ..., dfcasdm2: Incomplete = ..., casdm2: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: int | None = ..., dferi: Incomplete = ..., incl_2c: bool = ...) -> _Array: ...
def grad_elec_dferi(mc_grad: Incomplete, mo_cas: Incomplete = ..., ci: Incomplete = ..., dfcasdm2: Incomplete = ..., casdm2: Incomplete = ..., atmlst: Sequence[int] | _Array | None = ..., max_memory: int | None = ...) -> _Array: ...
