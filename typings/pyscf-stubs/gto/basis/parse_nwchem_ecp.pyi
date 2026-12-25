# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete

from pyscf.data.elements import _std_symbol as _std_symbol
from pyscf.lib.exceptions import BasisNotFoundError as BasisNotFoundError

DISABLE_EVAL: bool
MAXL: int
SPDF: str
MAPSPDF: Incomplete
ECP_DELIMITER: Incomplete
def parse(string: Incomplete, symb: Incomplete = ...) -> list[Any]: ...
def _parse_ecp(raw_ecp: Incomplete) -> list[Any]: ...
def load(basisfile: Incomplete, symb: Incomplete) -> list[Any]: ...
def _search_ecp(basisfile: Incomplete, symb: Incomplete) -> list[Any]: ...
def convert_ecp_to_nwchem(symb: Incomplete, ecp: Incomplete) -> str: ...
