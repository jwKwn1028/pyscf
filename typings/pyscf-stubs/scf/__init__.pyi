# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, TypeVar
from _typeshed import Incomplete
import pyscf.gto.mole
import pyscf.scf.dhf
import pyscf.scf.ghf
import pyscf.scf.hf
import pyscf.scf.rohf
import pyscf.scf.uhf
import pyscf.x2c.x2c
import pyscf.dft.dks
import pyscf.dft.gks
import pyscf.dft.rks
import pyscf.dft.roks
import pyscf.dft.uks

from pyscf import gto as gto
from pyscf.scf import hf as hf
from pyscf.scf import hf as _hf_rhf
from pyscf.scf import rohf as rohf
from pyscf.scf import hf_symm as hf_symm
from pyscf.scf import hf_symm as _hf_symm_rhf_symm
from pyscf.scf import uhf as uhf
from pyscf.scf import uhf_symm as uhf_symm
from pyscf.scf import ghf as ghf
from pyscf.scf import ghf_symm as ghf_symm
from pyscf.scf import dhf as dhf
from pyscf.scf import chkfile as chkfile
from pyscf.scf import addons as addons
from pyscf.scf import diis as diis
from pyscf.scf import dispersion as dispersion
from pyscf.scf.diis import CDIIS as _CDIIS_DIIS
from pyscf.scf.diis import CDIIS as CDIIS
from pyscf.scf.diis import EDIIS as EDIIS
from pyscf.scf.diis import ADIIS as ADIIS
from pyscf.scf.uhf import spin_square as spin_square
from pyscf.scf.hf import get_init_guess as get_init_guess
from pyscf.scf.addons import fast_newton as fast_newton
from pyscf import lib as lib
from pyscf.gto import mole as mole
from pyscf.lib import logger as logger
from pyscf.lib.scipy_helper import pivoted_cholesky as pivoted_cholesky
from pyscf.scf.smearing import SMEARING_METHOD as SMEARING_METHOD
from pyscf.scf.smearing import smearing as smearing
from pyscf.scf.smearing import smearing_ as smearing_
from pyscf.scf.addons import CHOLESKY_THRESHOLD as CHOLESKY_THRESHOLD
from pyscf.scf.addons import FORCE_PIVOTED_CHOLESKY as FORCE_PIVOTED_CHOLESKY
from pyscf.scf.addons import frac_occ_ as frac_occ_
from pyscf.scf.addons import frac_occ_ as _frac_occ__frac_occ
from pyscf.scf.addons import dynamic_occ_ as dynamic_occ_
from pyscf.scf.addons import dynamic_occ_ as _dynamic_occ__dynamic_occ
from pyscf.scf.addons import dynamic_level_shift_ as dynamic_level_shift_
from pyscf.scf.addons import dynamic_level_shift_ as _dynamic_level_shift__dynamic_level_shift
from pyscf.scf.addons import float_occ_ as float_occ_
from pyscf.scf.addons import float_occ_ as _float_occ__dynamic_sz_
from pyscf.scf.addons import float_occ_ as _float_occ__float_occ
from pyscf.scf.addons import follow_state_ as follow_state_
from pyscf.scf.addons import follow_state_ as _follow_state__follow_state
from pyscf.scf.addons import mom_occ_ as mom_occ_
from pyscf.scf.addons import mom_occ_ as _mom_occ__mom_occ
from pyscf.scf.addons import project_mo_nr2nr as project_mo_nr2nr
from pyscf.scf.addons import project_mo_nr2r as project_mo_nr2r
from pyscf.scf.addons import project_mo_r2r as project_mo_r2r
from pyscf.scf.addons import project_dm_nr2nr as project_dm_nr2nr
from pyscf.scf.addons import project_dm_nr2r as project_dm_nr2r
from pyscf.scf.addons import project_dm_r2r as project_dm_r2r
from pyscf.scf.addons import canonical_orth_ as canonical_orth_
from pyscf.scf.addons import partial_cholesky_orth_ as partial_cholesky_orth_
from pyscf.scf.addons import remove_linear_dep_ as remove_linear_dep_
from pyscf.scf.addons import remove_linear_dep_ as _remove_linear_dep__remove_linear_dep
from pyscf.scf.addons import convert_to_uhf as convert_to_uhf
from pyscf.scf.addons import convert_to_rhf as convert_to_rhf
from pyscf.scf.addons import convert_to_ghf as convert_to_ghf
from pyscf.scf.addons import get_ghf_orbspin as get_ghf_orbspin

_SCF_T = TypeVar('_SCF_T', bound=pyscf.scf.hf.SCF)
rhf = _hf_rhf
rhf_symm = _hf_symm_rhf_symm
DIIS = _CDIIS_DIIS
def HF(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.scf.hf.SCF: ...
def RHF(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.scf.hf.RHF: ...
def ROHF(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.scf.rohf.ROHF: ...
def UHF(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.scf.uhf.UHF: ...
def GHF(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.scf.ghf.GHF: ...
def DHF(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.scf.dhf.DHF: ...
def X2C(mol: pyscf.gto.mole.MoleBase, *args: Any) -> pyscf.x2c.x2c.SCF: ...
X2C_HF = X2C
def sfx2c1e(mf: _SCF_T) -> _SCF_T: ...
sfx2c = sfx2c1e
def density_fit(mf: _SCF_T, auxbasis: Incomplete = ..., with_df: Incomplete = ..., only_dfj: bool = ...) -> _SCF_T: ...
def newton(mf: _SCF_T) -> _SCF_T: ...
def KS(mol: pyscf.gto.mole.MoleBase, *args: Any, **kwargs: Any) -> pyscf.dft.rks.RKS | pyscf.dft.uks.UKS: ...
def RKS(mol: pyscf.gto.mole.MoleBase, *args: Any, **kwargs: Any) -> pyscf.dft.rks.RKS: ...
def ROKS(mol: pyscf.gto.mole.MoleBase, *args: Any, **kwargs: Any) -> pyscf.dft.roks.ROKS: ...
def UKS(mol: pyscf.gto.mole.MoleBase, *args: Any, **kwargs: Any) -> pyscf.dft.uks.UKS: ...
def GKS(mol: pyscf.gto.mole.MoleBase, *args: Any, **kwargs: Any) -> pyscf.dft.gks.GKS: ...
def DKS(mol: pyscf.gto.mole.MoleBase, *args: Any, **kwargs: Any) -> pyscf.dft.dks.DKS: ...
frac_occ = _frac_occ__frac_occ
dynamic_occ = _dynamic_occ__dynamic_occ
dynamic_level_shift = _dynamic_level_shift__dynamic_level_shift
dynamic_sz_ = _float_occ__dynamic_sz_
float_occ = _float_occ__float_occ
follow_state = _follow_state__follow_state
mom_occ = _mom_occ__mom_occ
remove_linear_dep = _remove_linear_dep__remove_linear_dep
