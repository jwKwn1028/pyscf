# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.ao2mo.incore import iden_coeffs as iden_coeffs
from pyscf.ao2mo.incore import _conc_mos as _conc_mos
from pyscf.ao2mo.outcore import _load_from_h5g as _load_from_h5g
from pyscf.ao2mo import _ao2mo as _ao2mo

IOBLK_SIZE: int
def general(eri: Incomplete, mo_coeffs: Incomplete, erifile: Incomplete, dataname: str = ..., ioblk_size: float = ..., compact: bool = ..., verbose: int | pyscf.lib.logger.Logger = ...) -> Incomplete: ...
