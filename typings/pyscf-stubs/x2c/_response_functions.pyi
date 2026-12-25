# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.scf.hf

from pyscf.x2c import x2c as x2c
from pyscf.scf._response_functions import _gen_ghf_response as _gen_ghf_response

_ArrayLike: TypeAlias = ArrayLike

def _gen_x2chf_response(mf: pyscf.scf.hf.SCF, mo_coeff: _ArrayLike | None = ..., mo_occ: _ArrayLike | None = ..., dm0: _ArrayLike | None = ..., with_j: bool = ..., hermi: int = ..., max_memory: float | None = ..., with_nlc: bool = ...) -> Incomplete: ...
