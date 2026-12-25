# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import TypeVar, overload
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from typing_extensions import TypeAlias
import pyscf.gto.mole
import pyscf.lib.misc
import pyscf.solvent.ddcosmo
import pyscf.solvent.ddpcm
import pyscf.solvent.pcm
import pyscf.solvent.pol_embed
import pyscf.solvent.smd

from pyscf.solvent import ddcosmo as ddcosmo
from pyscf.solvent import pcm as pcm
from pyscf.solvent import smd as smd

_ArrayLike: TypeAlias = ArrayLike

_M_T = TypeVar('_M_T', bound=pyscf.lib.misc.StreamObject)
@overload
def ddCOSMO(method_or_mol: pyscf.gto.mole.Mole, solvent_obj: str | None = ..., dm: _ArrayLike | None = ...) -> pyscf.solvent.ddcosmo.ddCOSMO: ...
@overload
def ddCOSMO(method_or_mol: _M_T, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> _M_T: ...
DDCOSMO = ddCOSMO
@overload
def ddPCM(method_or_mol: pyscf.gto.mole.Mole, solvent_obj: str | None = ..., dm: _ArrayLike | None = ...) -> pyscf.solvent.ddpcm.DDPCM: ...
@overload
def ddPCM(method_or_mol: _M_T, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> _M_T: ...
DDPCM = ddPCM
@overload
def PE(method_or_mol: pyscf.gto.mole.Mole, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> pyscf.solvent.pol_embed.PolEmbed: ...
@overload
def PE(method_or_mol: _M_T, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> _M_T: ...
@overload
def PCM(method_or_mol: pyscf.gto.mole.Mole, solvent_obj: str | None = ..., dm: _ArrayLike | None = ...) -> pyscf.solvent.pcm.PCM: ...
@overload
def PCM(method_or_mol: _M_T, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> _M_T: ...
@overload
def SMD(method_or_mol: pyscf.gto.mole.Mole, solvent_obj: str | None = ..., dm: _ArrayLike | None = ...) -> pyscf.solvent.smd.SMD: ...
@overload
def SMD(method_or_mol: _M_T, solvent_obj: Incomplete = ..., dm: _ArrayLike | None = ...) -> _M_T: ...
