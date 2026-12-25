# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.hessian.rhf

from pyscf.lib import logger as logger
from pyscf.scf.dispersion import check_disp as check_disp
from pyscf.scf.dispersion import parse_disp as parse_disp
from pyscf.scf.dispersion import _make_d4_model as _make_d4_model
from pyscf.scf.dispersion import _get_dispersion_mol as _get_dispersion_mol
from pyscf import hessian as hessian

_Array: TypeAlias = NDArray[Any]

def get_dispersion(hessobj: pyscf.hessian.rhf.HessianBase, disp: Incomplete = ..., with_3body: Incomplete = ...) -> _Array: ...
