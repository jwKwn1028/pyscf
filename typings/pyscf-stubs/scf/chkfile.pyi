# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole

from pyscf.lib.misc import H5FileWrap as H5FileWrap
from pyscf.lib.chkfile import load as _load_load_chkfile_key
from pyscf.lib.chkfile import load as load
from pyscf.lib.chkfile import dump as _dump_dump_chkfile_key
from pyscf.lib.chkfile import dump as dump
from pyscf.lib.chkfile import dump as _dump_save
from pyscf.lib.chkfile import load_mol as load_mol
from pyscf.lib.chkfile import save_mol as save_mol

_ArrayLike: TypeAlias = ArrayLike

load_chkfile_key = _load_load_chkfile_key
dump_chkfile_key = _dump_dump_chkfile_key
save = _dump_save
def load_scf(chkfile: str | bool) -> tuple[pyscf.gto.mole.Mole, Incomplete]: ...
def dump_scf(mol: pyscf.gto.mole.MoleBase, chkfile: str | bool, e_tot: Incomplete, mo_energy: _ArrayLike, mo_coeff: _ArrayLike, mo_occ: _ArrayLike, overwrite_mol: bool = ...) -> None: ...
