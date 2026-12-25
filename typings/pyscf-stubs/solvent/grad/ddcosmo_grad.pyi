# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf import df as df
from pyscf.dft import gen_grid as gen_grid
from pyscf.dft import numint as numint
from pyscf.symm import sph as sph
from pyscf.solvent import ddcosmo as ddcosmo
from pyscf.solvent._attach_solvent import _Solvation as _Solvation
from pyscf.solvent.grad.pcm import make_grad_object as make_grad_object
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.grad import rks as _rks_rks_grad
from pyscf.grad import tdrhf as _tdrhf_tdrhf_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
rks_grad = _rks_rks_grad
tdrhf_grad = _tdrhf_tdrhf_grad
def kernel(pcmobj: Incomplete, dm: _ArrayLike, verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
def make_L1(pcmobj: Incomplete, r_vdw: Incomplete, ylm_1sph: Incomplete, fi: Incomplete) -> _Array: ...
def multipoles1(r: Incomplete, lmax: int, reorder_dipole: bool = ...) -> list[Any]: ...
def regularize_xt1(t: Incomplete, eta: float) -> _Array: ...
def make_fi1(pcmobj: Incomplete, r_vdw: Incomplete) -> _Array: ...
def make_phi1(pcmobj: Incomplete, dm: _ArrayLike, r_vdw: Incomplete, ui: Incomplete, ylm_1sph: Incomplete) -> _Array: ...
def make_e_psi1(pcmobj: Incomplete, dm: _ArrayLike, r_vdw: Incomplete, ui: Incomplete, ylm_1sph: Incomplete, cached_pol: Incomplete, Xvec: Incomplete, L: Incomplete) -> _Array: ...
