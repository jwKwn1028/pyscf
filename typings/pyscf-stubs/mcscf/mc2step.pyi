# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Callable
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf.lib import logger as logger
from pyscf.mcscf import mc1step as mc1step

_ArrayLike: TypeAlias = ArrayLike

def kernel(casscf: Incomplete, mo_coeff: _ArrayLike, tol: float = ..., conv_tol_grad: float | None = ..., ci0: _ArrayLike | None = ..., callback: Callable[..., Any] | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., dump_chk: bool = ...) -> tuple[bool, Incomplete, Incomplete, Incomplete, Incomplete, Incomplete]: ...
