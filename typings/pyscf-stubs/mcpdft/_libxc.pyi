# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import numpy as np
from _typeshed import Incomplete
from typing_extensions import Self

from pyscf.dft.libxc import XC_ALIAS as XC_ALIAS
from pyscf.dft.libxc import XC_CODES as XC_CODES
from pyscf.dft.libxc import XC_KEYS as XC_KEYS
from pyscf.dft.libxc import hybrid_coeff as hybrid_coeff
from pyscf.dft.libxc import rsh_coeff as rsh_coeff
from pyscf import lib as lib

XC_ALIAS_KEYS: Incomplete
XC_TYPE_HDR: Incomplete
INTCODES_TYPES: Incomplete
INTCODES_HYB: Incomplete
def split_x_c_comma(xc: str) -> Incomplete: ...
def is_hybrid_or_rsh(xc_code: str | int | np.integer[Any]) -> bool: ...
def is_hybrid_xc(xc_code: str | int | np.integer[Any]) -> bool: ...
def parse_xc_formula(xc_code: str | int | np.integer[Any]) -> tuple[list[Any], list[Any]]: ...
def _parse_xc_formula(xc_code: str | int | np.integer[Any]) -> tuple[list[Any], list[Any]]: ...
def assemble_xc_formula(facs: Incomplete, terms: Incomplete) -> Incomplete: ...

class XCSplitError(RuntimeError):
    path: Incomplete
    message: Incomplete
    def __init__(self, xc: str) -> None: ...
    def extend(self, xc: str) -> None: ...
    def __call__(self, message: Incomplete) -> Self: ...
