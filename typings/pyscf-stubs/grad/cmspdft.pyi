# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.grad.rhf

from pyscf import ao2mo as ao2mo
from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.mcscf import newton_casscf as newton_casscf
from pyscf.mcpdft.cmspdft import coulomb_tensor as coulomb_tensor

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

def diab_response(mc_grad: Incomplete, Lis: _ArrayLike, mo: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
def diab_response_o0(mc_grad: Incomplete, Lis: Incomplete, mo: Incomplete = ..., ci: Incomplete = ..., eris: Incomplete = ..., **kwargs: Any) -> Incomplete: ...
def diab_grad(mc_grad: Incomplete, Lis: _ArrayLike, atmlst: list[Any] | None = ..., mo: _ArrayLike | None = ..., ci: Incomplete = ..., eris: Incomplete = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., **kwargs: Any) -> _Array: ...
def diab_grad_o0(mc_grad: Incomplete, Lis: Incomplete, atmlst: Sequence[int] | _Array | None = ..., mo: Incomplete = ..., ci: Incomplete = ..., eris: Incomplete = ..., mf_grad: pyscf.grad.rhf.GradientsBase | None = ..., **kwargs: Any) -> _Array: ...
