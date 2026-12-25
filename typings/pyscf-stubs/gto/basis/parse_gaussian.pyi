# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete

from pyscf.lib.exceptions import BasisNotFoundError as BasisNotFoundError

optimize_contraction: Incomplete
remove_zero: Incomplete
MAXL: int
SPDF: str
MAPSPDF: Incomplete
DELIMETER: str
def parse(string: Incomplete, optimize: bool = ...) -> Incomplete: ...
def load(basisfile: Incomplete, symb: Incomplete, optimize: bool = ...) -> Incomplete: ...
def search_seg(basisfile: Incomplete, symb: Incomplete) -> Incomplete: ...
def _parse(raw_basis: Incomplete, optimize: bool = ...) -> Incomplete: ...
