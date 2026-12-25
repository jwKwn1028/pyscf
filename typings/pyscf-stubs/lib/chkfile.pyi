# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.gto.mole

RANGE_TYPE: Incomplete
def load(chkfile: str | bool, key: str) -> Incomplete: ...
load_chkfile_key = load
def dump(chkfile: str, key: str, value: Incomplete) -> None: ...
dump_chkfile_key = dump
save = dump
def load_mol(chkfile: str | bool) -> pyscf.gto.mole.Mole: ...
def save_mol(mol: pyscf.gto.mole.MoleBase, chkfile: str | bool) -> None: ...
dump_mol = save_mol
