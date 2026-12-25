# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
import pyscf.ao2mo.addons
import pyscf.gto.mole

from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf.gto.basis import _format_basis_name as _format_basis_name
from pyscf import ao2mo as ao2mo
from pyscf.data import elements as elements
from pyscf.lib.exceptions import BasisNotFoundError as BasisNotFoundError
from pyscf.df.autoaux import autoaux as autoaux
from pyscf.df.autoaux import autoabs as autoabs
from pyscf.df.autoaux import _auto_aux_element as _auto_aux_element
from pyscf.data.elements import _rm_digit as _rm_digit

USE_VERSION_26_AUXBASIS: bool
DEFAULT_AUXBASIS: Incomplete
DEFAULT_AUXBASIS_JFIT_BSE: Incomplete
def _aug_etb_element(nuc_charge: Incomplete, basis: Incomplete, beta: Incomplete) -> list[Any]: ...
def aug_etb_for_dfbasis(mol: pyscf.gto.mole.MoleBase, dfbasis: Incomplete = ..., beta: Incomplete = ..., start_at: Incomplete = ...) -> dict[Any, Any]: ...
def aug_etb(mol: pyscf.gto.mole.MoleBase, beta: Incomplete = ...) -> dict[Any, Any]: ...
def make_auxbasis(mol: pyscf.gto.mole.MoleBase, *, xc: str = ..., mp2fit: bool = ...) -> dict[Any, Any]: ...
def make_auxmol(mol: pyscf.gto.mole.MoleBase, auxbasis: Incomplete = ...) -> pyscf.gto.mole.MoleBase: ...
def bse_predefined_auxbasis(mol: pyscf.gto.mole.MoleBase, basis: Incomplete, xc: str = ..., mp2fit: bool = ...) -> Incomplete: ...
def predefined_auxbasis(mol: pyscf.gto.mole.MoleBase, basis: Incomplete, xc: str = ..., mp2fit: bool = ...) -> Incomplete: ...

class load(pyscf.ao2mo.addons.load):
    def __init__(self, eri: Incomplete, dataname: str = ...) -> None: ...
