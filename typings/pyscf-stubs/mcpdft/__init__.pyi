# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias

from pyscf.mcpdft.mcpdft import get_mcpdft_child_class as get_mcpdft_child_class
from pyscf.mcpdft.otfnal import make_hybrid_fnal as _make_hybrid_fnal_hyb
from pyscf import mcscf as mcscf
from pyscf import gto as gto
from pyscf.lib import logger as logger
from pyscf.mcscf import mc1step as mc1step
from pyscf.mcscf import casci as casci

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

hyb = _make_hybrid_fnal_hyb
def _sanity_check_of_mol(mc_or_mf_or_mol: Incomplete) -> None: ...
def _MCPDFT(mc_class: Incomplete, mc_or_mf_or_mol: Incomplete, ot: Incomplete, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ..., frozen: int | Sequence[Any] | _Array | None = ..., **kwargs: Any) -> Incomplete: ...
def CASSCFPDFT(mc_or_mf_or_mol: Incomplete, ot: Incomplete, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ..., frozen: int | Sequence[Any] | _Array | None = ..., **kwargs: Any) -> Incomplete: ...
def CASCIPDFT(mc_or_mf_or_mol: Incomplete, ot: Incomplete, ncas: int, nelecas: int | Sequence[int], ncore: int | Sequence[int] | None = ..., **kwargs: Any) -> Incomplete: ...
CASSCF = CASSCFPDFT
CASCI = CASCIPDFT
mypath: Incomplete
myproppath: Incomplete

class MultiStateMCPDFTSolver:
    def PCM(self, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> Incomplete: ...
