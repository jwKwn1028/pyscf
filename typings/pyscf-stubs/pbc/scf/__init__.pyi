# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import pyscf.pbc.dft.krks
import pyscf.pbc.dft.kroks
import pyscf.pbc.dft.kuks
import pyscf.pbc.gto.cell
import pyscf.pbc.scf.hf
import pyscf.pbc.scf.kghf
import pyscf.pbc.scf.khf
import pyscf.pbc.scf.kuhf
import pyscf.pbc.dft.rks
import pyscf.pbc.dft.roks
import pyscf.pbc.dft.uks
import pyscf.pbc.scf.ghf
import pyscf.pbc.scf.rohf
import pyscf.pbc.scf.uhf

from pyscf.pbc import gto as gto
from pyscf.pbc.scf import hf as hf
from pyscf.pbc.scf import hf as _hf_rhf
from pyscf.pbc.scf import uhf as uhf
from pyscf.pbc.scf import rohf as rohf
from pyscf.pbc.scf import ghf as ghf
from pyscf.pbc.scf import khf as khf
from pyscf.pbc.scf import khf as _khf_krhf
from pyscf.pbc.scf import kuhf as kuhf
from pyscf.pbc.scf import krohf as krohf
from pyscf.pbc.scf import kghf as kghf
from pyscf.pbc.scf import khf_ksymm as khf_ksymm
from pyscf.pbc.scf import kuhf_ksymm as kuhf_ksymm
from pyscf.pbc.scf import kghf_ksymm as kghf_ksymm
from pyscf.pbc.scf import newton_ah as newton_ah
from pyscf.pbc.scf import addons as addons
from pyscf.pbc.lib import kpts as _kpts_libkpts
from pyscf.pbc.scf.krohf import KROHF as KROHF
from pyscf.pbc.scf.newton_ah import newton as newton

rhf = _hf_rhf
krhf = _khf_krhf
libkpts = _kpts_libkpts
def RHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.hf.RHF: ...
def UHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.uhf.UHF: ...
def GHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.ghf.GHF: ...
def ROHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.rohf.ROHF: ...
def KRHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.khf.KRHF: ...
def KUHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.kuhf.KUHF: ...
def KGHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.kghf.KGHF: ...
def HF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.hf.SCF: ...
def KHF(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.scf.khf.KSCF: ...
def KS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.rks.RKS | pyscf.pbc.dft.uks.UKS: ...
def KKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.krks.KRKS | pyscf.pbc.dft.kuks.KUKS: ...
def RKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.rks.RKS: ...
def ROKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.roks.ROKS: ...
def UKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.uks.UKS: ...
def KRKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.krks.KRKS: ...
def KROKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.kroks.KROKS: ...
def KUKS(cell: pyscf.pbc.gto.cell.Cell, *args: Any, **kwargs: Any) -> pyscf.pbc.dft.kuks.KUKS: ...
