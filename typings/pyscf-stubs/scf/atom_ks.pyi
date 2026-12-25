# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.dft.numint
import pyscf.dft.rks
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.atom_hf

from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.lib import parameters as _parameters_param
from pyscf.data import elements as elements
from pyscf.scf import atom_hf as atom_hf
from pyscf.scf.diis import ADIIS as ADIIS
from pyscf.dft import rks as rks

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

param = _parameters_param
def get_atm_nrks(mol: pyscf.gto.mole.MoleBase, atomic_configuration: Incomplete = ..., xc: str = ..., grid: Incomplete = ...) -> dict[Any, Any]: ...

class AtomSphAverageRKS(pyscf.dft.rks.RKS, pyscf.scf.atom_hf.AtomSphAverageRHF):
    _numint: pyscf.dft.numint.NumInt
    def __init__(self, mol: pyscf.gto.mole.MoleBase, *args: Any, **kwargs: Any) -> None: ...
    def eig(self, f: Incomplete, s: Incomplete, overwrite: bool = ..., x: Incomplete = ...) -> tuple[_Array, _Array]: ...
    def get_occ(self, mo_energy: _ArrayLike | None = ..., mo_coeff: _ArrayLike | None = ...) -> _Array: ...
    def get_grad(self, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, fock: _ArrayLike | None = ...) -> int: ...
    def build(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def check_linear_dependency(self, s: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
    def init_guess_by_minao(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
    def init_guess_by_atom(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
    def init_guess_by_1e(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
    def init_guess_by_chkfile(self, chkfile: str | bool | None = ..., project: bool | None = ...) -> _Array: ...
    def from_chk(self, chkfile: str | bool | None = ..., project: Incomplete = ...) -> _Array: ...
AtomSphericAverageRKS = AtomSphAverageRKS
