# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.gto.mole

from pyscf.lib.chkfile import load_mol as load_mol
from pyscf.lib.chkfile import load as load
from pyscf.lib.chkfile import dump as dump
from pyscf.lib.misc import H5FileWrap as H5FileWrap
from pyscf.mcscf.addons import StateAverageMixFCISolver as StateAverageMixFCISolver

def load_pdft(chkfile: str | bool) -> tuple[pyscf.gto.mole.Mole, Incomplete]: ...
def dump_mcpdft(mc: Incomplete, chkfile: str | bool | None = ..., key: str = ..., e_tot: Incomplete = ..., e_ot: Incomplete = ..., e_states: Incomplete = ..., e_mcscf: Incomplete = ..., mcscf_key: str = ...) -> None: ...
def dump_lpdft(mc: Incomplete, chkfile: str | bool | None = ..., key: str = ..., e_tot: Incomplete = ..., e_states: Incomplete = ..., e_mcscf: Incomplete = ..., ci: Incomplete = ..., mcscf_key: str = ...) -> None: ...
