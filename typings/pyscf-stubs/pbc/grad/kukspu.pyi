# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.pbc.grad.kuks
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts
import pyscf.scf.hf

from pyscf import lib as lib
from pyscf.dft.rkspu import _set_U as _set_U
from pyscf.pbc.dft.krkspu import _make_minao_lo as _make_minao_lo
from pyscf.lo.iao import reference_mol as reference_mol
from pyscf.pbc.grad import kuks as _kuks_kuks_grad
from pyscf.pbc.grad.krkspu import generate_first_order_local_orbitals as generate_first_order_local_orbitals

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

kuks_grad = _kuks_kuks_grad
def _hubbard_U_deriv1(mf: pyscf.scf.hf.SCF, dm: _ArrayLike | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> _Array: ...

class Gradients(pyscf.pbc.grad.kuks.Gradients):
    _dE_U: _Array
    def get_veff(self, dm: _ArrayLike | None = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
    def extra_force(self, atom_id: Incomplete, envs: Incomplete) -> Incomplete: ...
    def reset(self, cell: pyscf.pbc.gto.cell.Cell | None = ...) -> Self: ...
