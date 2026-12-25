# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lo.stability import stability_newton as stability_newton
from pyscf.pbc.lo.base import get_kmesh as get_kmesh
from pyscf.pbc.tools import k2gamma as k2gamma

def pipek_stability_jacobi(mlo: Incomplete, verbose: int | pyscf.lib.logger.Logger | None = ..., return_status: bool = ..., Rmax: float | None = ...) -> Incomplete: ...
