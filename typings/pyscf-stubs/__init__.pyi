# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, overload
from _typeshed import Incomplete
import pyscf.gto.mole
import pyscf.pbc.gto.cell

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf import scf as scf
from pyscf import ao2mo as ao2mo

__version__: str
PYSCF_EXT_PATH: Incomplete
def _get_void_ptr(arr: Incomplete) -> Incomplete: ...
DEBUG: bool
@overload
def M(*, a: None = ..., **kwargs: Any) -> pyscf.gto.mole.Mole: ...
@overload
def M(*, a: Incomplete, **kwargs: Any) -> pyscf.pbc.gto.cell.Cell: ...
