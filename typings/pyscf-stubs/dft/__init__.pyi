# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
import pyscf.dft.dks
import pyscf.dft.rkspu
import pyscf.dft.ukspu
import pyscf.gto.mole
import pyscf.dft.gks
import pyscf.dft.rks
import pyscf.dft.roks
import pyscf.dft.uks

from pyscf.dft import libxc as libxc
from pyscf.dft import xcfun as xcfun
from pyscf import gto as gto
from pyscf.dft import rks as rks
from pyscf.dft import roks as roks
from pyscf.dft import uks as uks
from pyscf.dft import gks as gks
from pyscf.dft import rks_symm as rks_symm
from pyscf.dft import uks_symm as uks_symm
from pyscf.dft import gks_symm as gks_symm
from pyscf.dft import dks as dks
from pyscf.dft import gen_grid as gen_grid
from pyscf.dft import gen_grid as _gen_grid_grid
from pyscf.dft import radi as radi
from pyscf.dft import numint as numint
from pyscf.df import density_fit as density_fit
from pyscf.dft.rks import KohnShamDFT as KohnShamDFT
from pyscf.dft.gen_grid import sg1_prune as sg1_prune
from pyscf.dft.gen_grid import nwchem_prune as nwchem_prune
from pyscf.dft.gen_grid import treutler_prune as treutler_prune
from pyscf.dft.gen_grid import stratmann as stratmann
from pyscf.dft.gen_grid import original_becke as original_becke
from pyscf.dft.gen_grid import Grids as Grids
from pyscf.data.radii import BRAGG as _BRAGG_BRAGG_RADII
from pyscf.data.radii import COVALENT as _COVALENT_COVALENT_RADII
from pyscf.dft.radi import delley as delley
from pyscf.dft.radi import mura_knowles as mura_knowles
from pyscf.dft.radi import gauss_chebyshev as gauss_chebyshev
from pyscf.dft.radi import treutler_ahlrichs as _treutler_ahlrichs_treutler
from pyscf.dft.radi import treutler_ahlrichs as treutler_ahlrichs
from pyscf.dft.radi import treutler_atomic_radii_adjust as treutler_atomic_radii_adjust
from pyscf.dft.radi import becke_atomic_radii_adjust as becke_atomic_radii_adjust
from pyscf.dft.dks import DKS as _DKS_UDKS
from pyscf.dft.dks import RDKS as RDKS

XC: Incomplete
grid = _gen_grid_grid
BRAGG_RADII = _BRAGG_BRAGG_RADII
COVALENT_RADII = _COVALENT_COVALENT_RADII
treutler = _treutler_ahlrichs_treutler
def KS(mol: pyscf.gto.mole.MoleBase, xc: str = ...) -> pyscf.dft.rks.RKS | pyscf.dft.uks.UKS: ...
DFT = KS
def RKS(mol: pyscf.gto.mole.MoleBase, xc: str = ...) -> pyscf.dft.rks.RKS: ...
def ROKS(mol: pyscf.gto.mole.MoleBase, xc: str = ...) -> pyscf.dft.roks.ROKS: ...
def UKS(mol: pyscf.gto.mole.MoleBase, xc: str = ...) -> pyscf.dft.uks.UKS: ...
def GKS(mol: pyscf.gto.mole.MoleBase, xc: str = ...) -> pyscf.dft.gks.GKS: ...
def DKS(mol: pyscf.gto.mole.MoleBase, xc: str = ...) -> pyscf.dft.dks.DKS: ...
UDKS = _DKS_UDKS
def X2C(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.dft.dks.KohnShamDFT: ...
X2C_KS = X2C
def RKSpU(mol: pyscf.gto.mole.MoleBase, xc: str = ..., **kwargs: Any) -> pyscf.dft.rkspu.RKSpU: ...
def UKSpU(mol: pyscf.gto.mole.MoleBase, xc: str = ..., **kwargs: Any) -> pyscf.dft.ukspu.UKSpU: ...
def RKS3C(mol: pyscf.gto.mole.MoleBase, method: str = ...) -> pyscf.dft.rks.RKS: ...
def UKS3C(mol: pyscf.gto.mole.MoleBase, method: str = ...) -> pyscf.dft.uks.UKS: ...
def ROKS3C(mol: pyscf.gto.mole.MoleBase, method: str = ...) -> pyscf.dft.roks.ROKS: ...
def GKS3C(mol: pyscf.gto.mole.MoleBase, method: str = ...) -> pyscf.dft.gks.GKS: ...
