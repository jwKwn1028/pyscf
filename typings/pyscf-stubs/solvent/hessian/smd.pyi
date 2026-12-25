# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias

from pyscf import scf as scf
from pyscf import lib as lib
from pyscf.solvent import smd as smd
from pyscf.solvent.grad import smd as _smd_smd_grad
from pyscf.solvent.grad import pcm as _pcm_pcm_grad
from pyscf.solvent.hessian import pcm as _pcm_pcm_hess
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]

smd_grad = _smd_smd_grad
pcm_grad = _pcm_pcm_grad
pcm_hess = _pcm_pcm_hess
def get_cds(smdobj: Incomplete) -> _Array: ...
