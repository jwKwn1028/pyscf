# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

import pyscf.pbc.gto.cell

from pyscf.lib.chkfile import load as _load_load_chkfile_key
from pyscf.lib.chkfile import load as load
from pyscf.lib.chkfile import dump as _dump_dump_chkfile_key
from pyscf.lib.chkfile import dump as dump
from pyscf.lib.chkfile import dump as _dump_save
from pyscf.lib.chkfile import save_mol as _save_mol_dump_cell
from pyscf.lib.chkfile import save_mol as _save_mol_save_cell

load_chkfile_key = _load_load_chkfile_key
dump_chkfile_key = _dump_dump_chkfile_key
save = _dump_save
def load_cell(chkfile: str | bool) -> pyscf.pbc.gto.cell.Cell: ...
dump_cell = _save_mol_dump_cell
save_cell = _save_mol_save_cell
