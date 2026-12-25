# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.grad.rhf
import pyscf.lib.logger

from pyscf.lib import logger as logger
from pyscf.scf.dispersion import _get_dispersion_mol as _get_dispersion_mol
from pyscf.scf.gcp import check_gcp as check_gcp
from pyscf.scf.gcp import _resolve_gcp as _resolve_gcp
from pyscf.scf.gcp import _method_of as _method_of
from pyscf import grad as grad

_Array: TypeAlias = NDArray[Any]

def get_gcp(mf_grad: pyscf.grad.rhf.GradientsBase, gcp: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
