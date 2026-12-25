# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.pbc.gto.cell

from pyscf.lib.chkfile import load as _load_load_chkfile_key
from pyscf.lib.chkfile import load as load
from pyscf.lib.chkfile import dump as _dump_dump_chkfile_key
from pyscf.lib.chkfile import dump as dump
from pyscf.lib.chkfile import dump as _dump_save
from pyscf.pbc.lib.chkfile import load_cell as load_cell
from pyscf.lib.chkfile import save_mol as _save_mol_save_cell
from pyscf.scf.chkfile import dump_scf as dump_scf

load_chkfile_key = _load_load_chkfile_key
dump_chkfile_key = _dump_dump_chkfile_key
save = _dump_save
save_cell = _save_mol_save_cell
def load_scf(chkfile: str | bool) -> tuple[pyscf.pbc.gto.cell.Cell, Incomplete]: ...
