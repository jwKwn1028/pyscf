# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import Self, TypeAlias
import pyscf.df.grad.rhf
import pyscf.dft.gen_grid
import pyscf.grad.rhf
import pyscf.gto.mole
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.df.incore import aux_e2 as aux_e2
from pyscf.dft import gen_grid as gen_grid
from pyscf.df.grad import rhf as _rhf_dfrhf_grad
from pyscf.sgx import sgx as sgx
from pyscf.sgx import sgx_jk as sgx_jk
from pyscf.gto.eval_gto import BLKSIZE as BLKSIZE
from pyscf.sgx.sgx_jk import SGX_BLKSIZE as SGX_BLKSIZE
from pyscf.grad.rks import grids_response_cc as grids_response_cc
from pyscf.grad.rks import get_dw_partition_sorted as get_dw_partition_sorted
from pyscf.dft import numint as _numint_ni

_ArrayLike: TypeAlias = ArrayLike

dfrhf_grad = _rhf_dfrhf_grad
ni = _numint_ni
def _gen_batch_nuc_grad(mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
def get_jk_grad(sgx: Incomplete, dm: _ArrayLike, hermi: int = ..., with_j: bool = ..., with_k: bool = ..., direct_scf_tol: float = ...) -> tuple[Incomplete, Incomplete]: ...
def scalable_grids_response_setup(grids: pyscf.dft.gen_grid.Grids, mol: pyscf.gto.mole.MoleBase | None = ...) -> tuple[Incomplete, Incomplete]: ...
def scalable_grids_response_cc(grids: pyscf.dft.gen_grid.Grids, blksize: int) -> Incomplete: ...
def get_k_grad_only(sgx: Incomplete, dm: _ArrayLike, hermi: int = ..., direct_scf_tol: float = ...) -> Incomplete: ...
def _get_jk(sgx: Incomplete, dm: _ArrayLike, hermi: int, with_j: Incomplete, with_k: Incomplete, direct_scf_tol: float) -> tuple[Incomplete, Incomplete]: ...
def get_jk(mf_grad: pyscf.grad.rhf.GradientsBase, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., vhfopt: Incomplete = ..., with_j: bool = ..., with_k: bool = ..., direct_scf_tol: float = ..., omega: float | None = ...) -> tuple[Incomplete, Incomplete]: ...

class _GradientsMixin:
    _keys: set[Any]
    sgx_grid_response: Incomplete
    def __init__(self, mf: pyscf.scf.hf.SCF) -> None: ...
    def check_sanity(self) -> None: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> Incomplete: ...

class Gradients(_GradientsMixin, pyscf.df.grad.rhf.Gradients):
    def get_jk(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., vhfopt: Incomplete = ..., with_j: bool = ..., with_k: bool = ..., direct_scf_tol: float = ..., omega: float | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
Grad = Gradients
