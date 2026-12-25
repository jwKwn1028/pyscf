# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.mspdft
import pyscf.gto.mole

from pyscf import lib as lib
from pyscf.grad import sacasscf as _sacasscf_sacasscf_grad
from pyscf.grad import mspdft as _mspdft_mspdft_grad
from pyscf.grad import mcpdft as _mcpdft_mcpdft_grad
from pyscf.df.grad import casscf as _casscf_dfcasscf_grad
from pyscf.df.grad import sacasscf as _sacasscf_dfsacasscf_grad
from pyscf.df.grad import rhf as _rhf_dfrhf_grad

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

sacasscf_grad = _sacasscf_sacasscf_grad
mspdft_grad = _mspdft_mspdft_grad
mcpdft_grad = _mcpdft_mcpdft_grad
dfcasscf_grad = _casscf_dfcasscf_grad
dfsacasscf_grad = _sacasscf_dfsacasscf_grad
dfrhf_grad = _rhf_dfrhf_grad

class Gradients(pyscf.grad.mspdft.Gradients):
    auxbasis_response: Incomplete
    def __init__(self, pdft: Incomplete) -> None: ...
    def make_fcasscf(self, state: Incomplete = ..., casscf_attr: Incomplete = ..., fcisolver_attr: Incomplete = ...) -> Incomplete: ...
    def get_ham_response(self, **kwargs: Any) -> Incomplete: ...
    def get_LdotJnuc(self, Lvec: Incomplete, **kwargs: Any) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
