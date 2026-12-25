# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import numpy as np
from _typeshed import Incomplete
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf import scf as scf

dispersion: Incomplete
dftd3: Incomplete
dftd4: Incomplete
DFTD4_RECOMMENDATIONS: bool
DISP_VERSIONS: Incomplete
XC_MAP: Incomplete
_white_list: Incomplete
_black_list: Incomplete
def parse_dft(xc_code: str | int | np.integer[Any]) -> Incomplete: ...
def parse_disp(dft_method: str | None = ..., disp: str | None = ...) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def check_disp(mf: pyscf.scf.hf.SCF, disp: bool | str | None = ...) -> bool: ...
def _get_dispersion_mol(mol: pyscf.gto.mole.MoleBase) -> tuple[pyscf.gto.mole.MoleBase, Incomplete]: ...
def _make_d4_model(mol: pyscf.gto.mole.MoleBase, method: Incomplete, with_3body: Incomplete) -> Incomplete: ...
def get_dispersion(mf: pyscf.scf.hf.SCF, disp: str | None = ..., with_3body: bool | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
