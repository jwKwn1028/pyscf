# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import scf as scf
from pyscf import dft as dft
from pyscf import gto as gto
from pyscf import hessian as hessian
from pyscf.eph import rhf as _rhf_rhf_eph
from pyscf.lib import logger as logger
from pyscf.data.nist import MP_ME as MP_ME

_Array: TypeAlias = NDArray[Any]

rhf_eph = _rhf_rhf_eph
CUTOFF_FREQUENCY: Incomplete
KEEP_IMAG_FREQUENCY: Incomplete
def run_mfs(mf: pyscf.scf.hf.SCF, mols_a: Incomplete, mols_b: Incomplete) -> list[Any]: ...
def get_mode(mf: pyscf.scf.hf.SCF, cutoff_frequency: Incomplete = ..., keep_imag_frequency: Incomplete = ...) -> tuple[Incomplete, _Array]: ...
def gen_moles(mol: pyscf.gto.mole.MoleBase, disp: Incomplete) -> tuple[list[Any], list[Any]]: ...
def get_vmat(mf: pyscf.scf.hf.SCF, mfset: Incomplete, disp: Incomplete) -> _Array: ...
def kernel(mf: pyscf.scf.hf.SCF, disp: Incomplete = ..., mo_rep: bool = ..., cutoff_frequency: Incomplete = ..., keep_imag_frequency: Incomplete = ...) -> tuple[_Array, Incomplete]: ...
