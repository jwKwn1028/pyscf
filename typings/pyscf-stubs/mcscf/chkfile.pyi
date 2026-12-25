# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.mcscf.casci

from pyscf.lib.misc import H5FileWrap as H5FileWrap
from pyscf.lib.chkfile import load as load
from pyscf.lib.chkfile import load_mol as load_mol
from pyscf.lib.chkfile import dump as dump
from pyscf.mcscf.addons import StateAverageMixFCISolver as StateAverageMixFCISolver

_ArrayLike: TypeAlias = ArrayLike

def load_mcscf(chkfile: str | bool) -> tuple[pyscf.gto.mole.Mole, Incomplete]: ...
def dump_mcscf(mc: pyscf.mcscf.casci.CASBase, chkfile: str | bool | None = ..., key: str = ..., e_tot: Incomplete = ..., mo_coeff: _ArrayLike | None = ..., ncore: int | Sequence[int] | None = ..., ncas: int | None = ..., nelecas: int | Sequence[int] | None = ..., mo_occ: _ArrayLike | None = ..., mo_energy: _ArrayLike | None = ..., e_cas: Incomplete = ..., ci_vector: Incomplete = ..., casdm1: Incomplete = ..., overwrite_mol: bool = ...) -> None: ...
