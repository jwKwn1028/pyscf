# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.gto.moleintor import libcgto as libcgto

_Array: TypeAlias = NDArray[Any]

def ft_aopair(mol: pyscf.gto.mole.MoleBase, Gv: Incomplete, shls_slice: Sequence[int] | None = ..., aosym: str = ..., b: Incomplete = ..., gxyz: Incomplete = ..., Gvbase: Incomplete = ..., out: _Array | None = ..., intor: str = ..., comp: int = ..., q: Incomplete = ..., return_complex: bool = ..., ovlp_mask: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
def ft_ao(mol: pyscf.gto.mole.MoleBase, Gv: Incomplete, shls_slice: Sequence[int] | None = ..., b: Incomplete = ..., gxyz: Incomplete = ..., Gvbase: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> _Array: ...
