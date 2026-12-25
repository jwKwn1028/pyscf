# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.lib.logger
import pyscf.mcscf.casci
import pyscf.solvent._attach_solvent

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.solvent._attach_solvent import _Solvation as _Solvation
from pyscf.solvent._attach_solvent import _for_casscf as _for_casscf
from pyscf.solvent._attach_solvent import _states_dm1_ao as _states_dm1_ao
from pyscf.solvent._attach_solvent import CASSCFWithSolvent as CASSCFWithSolvent

_ArrayLike: TypeAlias = ArrayLike

def _for_mcpdft(mc: pyscf.mcscf.casci.CASBase, solvent_obj: Incomplete, dm: _ArrayLike | None = ...) -> Incomplete: ...
def _for_lpdft(mc: pyscf.mcscf.casci.CASBase, solvent_obj: Incomplete, dm: _ArrayLike | None = ...) -> Incomplete: ...

class MCPDFTWithSolvent(pyscf.solvent._attach_solvent.CASSCFWithSolvent):
    _e_states_corrected: Incomplete
    _e_tot_without_solvent: Incomplete
    with_solvent: Incomplete
    e_mcscf: Incomplete
    e_cas: Incomplete
    ci: Incomplete
    mo_coeff: Incomplete
    mo_energy: Incomplete
    e_tot: Incomplete
    e_states: Incomplete
    def __init__(self, mc: pyscf.mcscf.casci.CASBase, solvent: Incomplete) -> None: ...
    def undo_solvent(self) -> Incomplete: ...
    def optimize_mcscf_(self, mo_coeff: _ArrayLike | None = ..., ci0: _ArrayLike | None = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, Incomplete]: ...
    def compute_pdft_energy_(self, mo_coeff: _ArrayLike | None = ..., ci: Incomplete = ..., ot: Incomplete = ..., otxc: Incomplete = ..., grids_level: Incomplete = ..., grids_attr: Incomplete = ..., dump_chk: bool = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete, Incomplete]: ...
    def nuc_grad_method(self) -> Incomplete: ...
    def to_gpu(self) -> Incomplete: ...
    def Gradients(self) -> Incomplete: ...

class LPDFTWithSolvent(pyscf.solvent._attach_solvent.CASSCFWithSolvent):
    lpdft_conv_tol: float
    lpdft_max_iter: Incomplete
    _e_states_corrected: Incomplete
    _e_states_uncorrected: Incomplete
    _e_tot_without_solvent: Incomplete
    with_solvent: Incomplete
    e_mcscf: Incomplete
    e_cas: Incomplete
    ci: Incomplete
    mo_coeff: Incomplete
    mo_energy: Incomplete
    e_tot: Incomplete
    e_states: Incomplete
    si_pdft: Incomplete
    lpdft_ham: Incomplete
    def __init__(self, mc: pyscf.mcscf.casci.CASBase, solvent: Incomplete) -> None: ...
    def undo_solvent(self) -> Incomplete: ...
    def optimize_mcscf_(self, mo_coeff: _ArrayLike | None = ..., ci0: _ArrayLike | None = ..., **kwargs: Any) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, Incomplete]: ...
    def get_solv_dms(self) -> list[Any]: ...
    def kernel(self, mo_coeff: _ArrayLike | None = ..., ci0: _ArrayLike | None = ..., ot: Incomplete = ..., verbose: int | pyscf.lib.logger.Logger | None = ..., dump_chk: bool = ...) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, Incomplete, Incomplete]: ...
    def _finalize_lin(self) -> None: ...
    def nuc_grad_method(self) -> Incomplete: ...
    def to_gpu(self) -> Incomplete: ...
    def Gradients(self) -> Incomplete: ...
