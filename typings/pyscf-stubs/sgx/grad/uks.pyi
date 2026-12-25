# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import Self, TypeAlias
import pyscf.df.grad.uks
import pyscf.gto.mole
import pyscf.sgx.grad.rhf

from pyscf.df.grad import uks as _uks_dfuks_grad
from pyscf.sgx.grad.rhf import get_jk as get_jk
from pyscf.sgx.grad.rhf import _GradientsMixin as _GradientsMixin

_ArrayLike: TypeAlias = ArrayLike

dfuks_grad = _uks_dfuks_grad

class Gradients(pyscf.sgx.grad.rhf._GradientsMixin, pyscf.df.grad.uks.Gradients):
    def get_jk(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., vhfopt: Incomplete = ..., with_j: bool = ..., with_k: bool = ..., direct_scf_tol: float = ..., omega: float | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
Grad = Gradients
