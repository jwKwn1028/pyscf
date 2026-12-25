# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.pbc.dft.kuks_ksymm
import pyscf.pbc.gto.cell
import pyscf.pbc.lib.kpts

from pyscf import lib as lib
from pyscf.lib import logger as logger
from pyscf.pbc.dft import kukspu as kukspu
from pyscf.pbc.dft import kuks_ksymm as kuks_ksymm
from pyscf.pbc.lib import kpts as _kpts_libkpts

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libkpts = _kpts_libkpts
def get_veff(ks: Incomplete, cell: pyscf.pbc.gto.cell.Cell | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...

class KsymAdaptedKUKSpU(pyscf.pbc.dft.kuks_ksymm.KsymAdaptedKUKS):
    kpt: _Array
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints = ..., xc: str = ..., exxdiv: Incomplete = ..., U_idx: Incomplete = ..., U_val: Incomplete = ..., C_ao_lo: Incomplete = ..., minao_ref: Incomplete = ..., **kwargs: Any) -> None: ...
    def get_veff(self, cell: pyscf.pbc.gto.cell.Cell | None = ..., dm: _ArrayLike | None = ..., dm_last: _ArrayLike | None = ..., vhf_last: _ArrayLike | None = ..., hermi: int = ..., kpts: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ..., kpts_band: _ArrayLike | pyscf.pbc.lib.kpts.KPoints | None = ...) -> Incomplete: ...
    def energy_elec(self, dm_kpts: _ArrayLike | None = ..., h1e_kpts: _ArrayLike | None = ..., vhf: _ArrayLike | None = ...) -> tuple[Incomplete, Incomplete]: ...
    def to_hf(self, *args: Any, **kwargs: Any) -> Incomplete: ...
    def init_guess_by_minao(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
    def init_guess_by_atom(self, mol: pyscf.gto.mole.MoleBase | None = ...) -> _Array: ...
KUKSpU = KsymAdaptedKUKSpU
