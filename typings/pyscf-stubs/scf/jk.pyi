# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.scf import _vhf as _vhf

_ArrayLike: TypeAlias = ArrayLike

def get_jk(mols: pyscf.gto.mole.MoleBase, dms: _ArrayLike, scripts: Incomplete = ..., intor: str = ..., aosym: int | str = ..., comp: int | None = ..., hermi: int = ..., shls_slice: Sequence[int] | None = ..., verbose: int | pyscf.lib.logger.Logger = ..., vhfopt: Incomplete = ...) -> Incomplete: ...
jk_build = get_jk
