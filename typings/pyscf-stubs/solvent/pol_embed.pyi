# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import Self, TypeAlias
import pyscf.gto.mole
import pyscf.lib.logger
import pyscf.lib.misc
import pyscf.mcscf.casci
import pyscf.scf.hf
import pyscf.solvent._attach_solvent

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf import gto as gto
from pyscf import scf as scf
from pyscf import df as df
from pyscf.solvent import _attach_solvent as _attach_solvent
from pyscf.data import elements as elements

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

min_version: str
def pe_for_scf(mf: pyscf.scf.hf.SCF, solvent_obj: Incomplete, dm: _ArrayLike | None = ...) -> pyscf.scf.hf.SCF: ...
def pe_for_casscf(mc: pyscf.mcscf.casci.CASBase, solvent_obj: Incomplete, dm: _ArrayLike | None = ...) -> Incomplete: ...
def pe_for_casci(mc: pyscf.mcscf.casci.CASBase, solvent_obj: Incomplete, dm: _ArrayLike | None = ...) -> Incomplete: ...
def pe_for_post_scf(method: Incomplete, solvent_obj: Incomplete, dm: _ArrayLike | None = ...) -> Incomplete: ...
def pe_for_tdscf(method: Incomplete, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ..., equilibrium_solvation: bool = ...) -> Incomplete: ...
_pe_ecps: Incomplete
def _get_element_row(symbol: Incomplete) -> int: ...

class TDSCFWithSolvent(pyscf.solvent._attach_solvent.TDSCFWithSolvent):
    def gen_response(self, *args: Any, **kwargs: Any) -> Incomplete: ...

class PolEmbed(pyscf.lib.misc.StreamObject):
    _keys: set[Any]
    _dm: Incomplete
    v: Incomplete
    e: Incomplete
    ecpmol: Incomplete
    V_es: Incomplete
    potentials: Incomplete
    cppe_state: Incomplete
    eef: Incomplete
    do_ecp: Incomplete
    options: Incomplete
    equilibrium_solvation: Incomplete
    frozen: Incomplete
    state_id: Incomplete
    conv_tol: float
    max_cycle: Incomplete
    max_memory: Incomplete
    stdout: Incomplete
    mol: pyscf.gto.mole.MoleBase
    V_ecp: _Array
    def __init__(self, mol: pyscf.gto.mole.MoleBase, options_or_potfile: Incomplete) -> None: ...
    def build(self) -> Self: ...
    def dump_flags(self, verbose: int | pyscf.lib.logger.Logger | None = ...) -> Self: ...
    def _create_cppe_state(self, mol: pyscf.gto.mole.MoleBase) -> Incomplete: ...
    def reset(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> Self: ...
    def solvation_type(self) -> str: ...
    def kernel(self, dm: _ArrayLike, elec_only: bool = ...) -> tuple[Incomplete, Incomplete]: ...
    def effective_dipole_operator(self) -> list[Any]: ...
    def _exec_cppe(self, dm: _ArrayLike, elec_only: bool = ...) -> tuple[Incomplete, Incomplete]: ...
    def _compute_multipole_potential_integrals(self, all_sites: Incomplete, all_orders: Incomplete, all_moments: Incomplete, n_chunks: Incomplete = ...) -> Incomplete: ...
    def _B_dot_x(self, dm: _ArrayLike) -> _Array: ...
    def nuc_grad_method(self, grad_method: Incomplete) -> Incomplete: ...
