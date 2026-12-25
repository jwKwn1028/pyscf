# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import numpy as np
from _typeshed import Incomplete
import pyscf.lib.logger
import pyscf.scf.hf

from pyscf.lib import logger as logger
from pyscf.scf.dispersion import _get_dispersion_mol as _get_dispersion_mol
from pyscf import scf as scf

_gcp: Incomplete
GCP_METHODS: Incomplete
def parse_gcp(xc_code: str | int | np.integer[Any]) -> Incomplete: ...
def _resolve_gcp(method: Incomplete, gcp: Incomplete) -> Incomplete: ...
def _method_of(mf: pyscf.scf.hf.SCF) -> Incomplete: ...
def check_gcp(mf: pyscf.scf.hf.SCF, gcp: bool | str | None = ...) -> bool: ...
def get_gcp(mf: pyscf.scf.hf.SCF, gcp: bool | str | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> Incomplete: ...
