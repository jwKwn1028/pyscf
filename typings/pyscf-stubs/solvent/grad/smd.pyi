# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf import lib as lib
from pyscf.grad import rhf as _rhf_rhf_grad
from pyscf.solvent import smd as smd
from pyscf.solvent.grad import pcm as _pcm_pcm_grad
from pyscf.lib import logger as logger
from pyscf.solvent.grad.pcm import make_grad_object as make_grad_object

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

rhf_grad = _rhf_rhf_grad
pcm_grad = _pcm_pcm_grad
def grad_solver(pcmobj: Incomplete, dm: _ArrayLike) -> _Array: ...
def get_cds(smdobj: Incomplete) -> Incomplete: ...
