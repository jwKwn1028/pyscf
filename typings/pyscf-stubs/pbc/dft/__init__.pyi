# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import pyscf.pbc.dft.krks
import pyscf.pbc.dft.kuks
import pyscf.pbc.gto.cell
import pyscf.pbc.dft.gks
import pyscf.pbc.dft.rks
import pyscf.pbc.dft.roks
import pyscf.pbc.dft.uks

from pyscf.pbc import gto as gto
from pyscf.pbc.dft.gen_grid import UniformGrids as UniformGrids
from pyscf.pbc.dft.gen_grid import BeckeGrids as BeckeGrids
from pyscf.pbc.dft import rks as rks
from pyscf.pbc.dft import uks as uks
from pyscf.pbc.dft import roks as roks
from pyscf.pbc.dft import gks as gks
from pyscf.pbc.dft import krks as krks
from pyscf.pbc.dft import kuks as kuks
from pyscf.pbc.dft import kroks as kroks
from pyscf.pbc.dft import kgks as kgks
from pyscf.pbc.dft import krks_ksymm as krks_ksymm
from pyscf.pbc.dft import kuks_ksymm as kuks_ksymm
from pyscf.pbc.dft import krkspu as krkspu
from pyscf.pbc.dft import kukspu as kukspu
from pyscf.pbc.dft import krkspu_ksymm as krkspu_ksymm
from pyscf.pbc.dft import kukspu_ksymm as kukspu_ksymm
from pyscf.pbc.dft.rks import KohnShamDFT as KohnShamDFT
from pyscf.pbc.lib import kpts as _kpts_libkpts
from pyscf.pbc.dft.kroks import KROKS as KROKS
from pyscf.pbc.dft.kgks import KGKS as KGKS

libkpts = _kpts_libkpts
def KRKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.krks.KRKS: ...
def KUKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.kuks.KUKS: ...
def KRKSpU(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.krks.KRKS: ...
def KUKSpU(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.kuks.KUKS: ...
def RKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.rks.RKS: ...
def UKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.uks.UKS: ...
def GKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.gks.GKS: ...
def ROKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.roks.ROKS: ...
def KS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.rks.RKS | pyscf.pbc.dft.uks.UKS: ...
def KKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.krks.KRKS | pyscf.pbc.dft.kuks.KUKS: ...
