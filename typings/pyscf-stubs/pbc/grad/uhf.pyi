# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.grad.rhf
import pyscf.gto.mole
import pyscf.pbc.grad.rhf
import pyscf.pbc.gto.cell

from pyscf.lib import logger as logger
from pyscf.grad import uhf as _uhf_mol_uhf
from pyscf.grad.rhf import _write as _write
from pyscf.pbc.gto.pseudo import pp_int as pp_int
from pyscf.pbc.grad import rhf as _rhf_rhf_grad
from pyscf.pbc.lib.kpts_helper import is_zero as _is_zero_gamma_point
from pyscf.pbc.dft.multigrid.multigrid_pair import MultiGridNumInt as _MultiGridNumInt_MultiGridNumInt2

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

mol_uhf = _uhf_mol_uhf
rhf_grad = _rhf_rhf_grad
gamma_point = _is_zero_gamma_point
MultiGridNumInt2 = _MultiGridNumInt_MultiGridNumInt2
def grad_elec(mf_grad: pyscf.grad.rhf.GradientsBase, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., kpt: _ArrayLike = ...) -> Incomplete: ...
def get_veff(mf_grad: pyscf.grad.rhf.GradientsBase, cell: pyscf.pbc.gto.cell.Cell, dm: _ArrayLike, kpt: _ArrayLike = ...) -> Incomplete: ...

class Gradients(pyscf.pbc.grad.rhf.GradientsBase):
    def get_veff(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., dm: _ArrayLike | None = ..., kpt: _ArrayLike = ...) -> Incomplete: ...
    def make_rdm1e(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ...) -> _Array: ...
    def grad_elec(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., atmlst: Sequence[int] | _Array | None = ..., kpt: _ArrayLike = ...) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def get_j(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def get_k(self, mol: pyscf.gto.mole.MoleBase | None = ..., dm: _ArrayLike | None = ..., hermi: int = ..., omega: float | None = ...) -> _Array: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> int: ...
