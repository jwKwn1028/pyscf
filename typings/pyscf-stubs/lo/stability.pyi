# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.scf.stability import STAB_NROOTS as STAB_NROOTS
from pyscf.scf.stability import STAB_TOL as STAB_TOL
from pyscf.scf.stability import dump_status as dump_status

def stability_newton(mlo: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ..., nroots: int = ..., tol: float = ...) -> Incomplete: ...
def stability_loop(mlo: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ..., max_cycle: int = ..., backend: str = ...) -> Incomplete: ...
def pipek_stability_jacobi(mlo: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ...) -> Incomplete: ...
