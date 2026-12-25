# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete

from pyscf import ao2mo as ao2mo
from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc.df import df as df
from pyscf.pbc.mp.kmp2 import get_frozen_mask as get_frozen_mask
from pyscf.pbc.mp.kmp2 import get_nocc as get_nocc
from pyscf.pbc.mp.kmp2 import get_nmo as get_nmo
from pyscf.pbc.mp.kmp2 import padded_mo_coeff as padded_mo_coeff
from pyscf.pbc.mp.kmp2 import padding_k_idx as padding_k_idx

def _amplitude_memory(myadc: Incomplete, dtype: Incomplete) -> Incomplete: ...
def _eri_storage(myadc: Incomplete, eris: Incomplete) -> Incomplete: ...
def transform_integrals_incore(myadc: Incomplete) -> Incomplete: ...
def transform_integrals_outcore(myadc: Incomplete) -> Incomplete: ...
def transform_integrals_df(myadc: Incomplete) -> Incomplete: ...
def calculate_chunk_size(myadc: Incomplete) -> int: ...
