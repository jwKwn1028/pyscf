# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.cc.ccsd
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.lib.misc import tril_product as tril_product
from pyscf.pbc import scf as scf
from pyscf.pbc.lib import kpts_helper as kpts_helper
from pyscf.lib.numpy_helper import cartesian_prod as cartesian_prod
from pyscf.lib.parameters import LOOSE_ZERO_TOL as LOOSE_ZERO_TOL
from pyscf.lib.parameters import LARGE_DENOM as LARGE_DENOM
from pyscf.pbc.cc.kccsd_t_rhf import _get_epqr as _get_epqr
from pyscf.pbc.mp.kmp2 import get_frozen_mask as get_frozen_mask
from pyscf.pbc.mp.kmp2 import get_nocc as get_nocc
from pyscf.pbc.mp.kmp2 import get_nmo as get_nmo
from pyscf.pbc.mp.kmp2 import padded_mo_coeff as padded_mo_coeff
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx
from pyscf.lib.numpy_helper import einsum as einsum

_ArrayLike: TypeAlias = ArrayLike

def kernel(mycc: pyscf.cc.ccsd.CCSDBase, eris: Incomplete, t1: _ArrayLike | None = ..., t2: _ArrayLike | None = ..., max_memory: float = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
