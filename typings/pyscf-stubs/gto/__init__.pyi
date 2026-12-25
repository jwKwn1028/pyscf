# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from pyscf.gto import mole as mole
from pyscf.gto import basis as basis
from pyscf.gto.basis import parse as parse
from pyscf.gto.basis import load as load
from pyscf.gto.basis import parse_ecp as parse_ecp
from pyscf.gto.basis import load_ecp as load_ecp
from pyscf.gto.moleintor import getints as getints
from pyscf.gto.moleintor import getints_by_shell as getints_by_shell
from pyscf.gto.eval_gto import eval_gto as eval_gto
from pyscf.gto import ecp as ecp
from pyscf import lib as lib
from pyscf.lib import parameters as _parameters_param
from pyscf.data import elements as elements
from pyscf.lib import logger as logger
from pyscf.gto import cmd_args as cmd_args
from pyscf.gto import moleintor as moleintor
from pyscf.gto.ecp import core_configuration as core_configuration
from pyscf.data.elements import ELEMENTS as ELEMENTS
from pyscf.data.elements import NUC as _NUC_ELEMENTS_PROTON
from pyscf.data.elements import charge as charge
from pyscf.data.elements import is_ghost_atom as is_ghost_atom
from pyscf.lib.exceptions import BasisNotFoundError as BasisNotFoundError
from pyscf.lib.exceptions import PointGroupSymmetryError as PointGroupSymmetryError
from pyscf.gto.mole import CHARGE_OF as CHARGE_OF
from pyscf.gto.mole import PTR_COORD as PTR_COORD
from pyscf.gto.mole import NUC_MOD_OF as NUC_MOD_OF
from pyscf.gto.mole import PTR_ZETA as PTR_ZETA
from pyscf.gto.mole import PTR_FRAC_CHARGE as PTR_FRAC_CHARGE
from pyscf.gto.mole import PTR_RADIUS as PTR_RADIUS
from pyscf.gto.mole import ATM_SLOTS as ATM_SLOTS
from pyscf.gto.mole import ATOM_OF as ATOM_OF
from pyscf.gto.mole import ANG_OF as ANG_OF
from pyscf.gto.mole import NPRIM_OF as NPRIM_OF
from pyscf.gto.mole import NCTR_OF as NCTR_OF
from pyscf.gto.mole import RADI_POWER as RADI_POWER
from pyscf.gto.mole import KAPPA_OF as KAPPA_OF
from pyscf.gto.mole import SO_TYPE_OF as SO_TYPE_OF
from pyscf.gto.mole import PTR_EXP as PTR_EXP
from pyscf.gto.mole import PTR_COEFF as PTR_COEFF
from pyscf.gto.mole import BAS_SLOTS as BAS_SLOTS
from pyscf.gto.mole import PTR_EXPCUTOFF as PTR_EXPCUTOFF
from pyscf.gto.mole import PTR_COMMON_ORIG as PTR_COMMON_ORIG
from pyscf.gto.mole import PTR_RINV_ORIG as PTR_RINV_ORIG
from pyscf.gto.mole import PTR_RINV_ZETA as PTR_RINV_ZETA
from pyscf.gto.mole import PTR_RANGE_OMEGA as PTR_RANGE_OMEGA
from pyscf.gto.mole import PTR_F12_ZETA as PTR_F12_ZETA
from pyscf.gto.mole import PTR_GTG_ZETA as PTR_GTG_ZETA
from pyscf.gto.mole import NGRIDS as NGRIDS
from pyscf.gto.mole import PTR_GRIDS as PTR_GRIDS
from pyscf.gto.mole import AS_RINV_ORIG_ATOM as AS_RINV_ORIG_ATOM
from pyscf.gto.mole import AS_ECPBAS_OFFSET as AS_ECPBAS_OFFSET
from pyscf.gto.mole import AS_NECPBAS as AS_NECPBAS
from pyscf.gto.mole import PTR_ENV_START as PTR_ENV_START
from pyscf.gto.mole import NUC_POINT as NUC_POINT
from pyscf.gto.mole import NUC_GAUSS as NUC_GAUSS
from pyscf.gto.mole import NUC_FRAC_CHARGE as NUC_FRAC_CHARGE
from pyscf.gto.mole import NUC_ECP as NUC_ECP
from pyscf.gto.mole import BASE as BASE
from pyscf.gto.mole import NORMALIZE_GTO as NORMALIZE_GTO
from pyscf.gto.mole import DISABLE_EVAL as DISABLE_EVAL
from pyscf.gto.mole import ARGPARSE as ARGPARSE
from pyscf.gto.mole import DUMPINPUT as DUMPINPUT
from pyscf.gto.mole import BSE_META as BSE_META
from pyscf.gto.mole import NUMBERED_ATOM_LABEL as NUMBERED_ATOM_LABEL
from pyscf.gto.mole import M as M
from pyscf.gto.mole import gaussian_int as gaussian_int
from pyscf.gto.mole import gto_norm as gto_norm
from pyscf.gto.mole import cart2sph as cart2sph
from pyscf.gto.mole import cart2spinor_kappa as cart2spinor_kappa
from pyscf.gto.mole import cart2spinor_kappa as _cart2spinor_kappa_cart2j_kappa
from pyscf.gto.mole import cart2spinor_l as cart2spinor_l
from pyscf.gto.mole import cart2spinor_l as _cart2spinor_l_cart2j_l
from pyscf.gto.mole import sph2spinor_kappa as sph2spinor_kappa
from pyscf.gto.mole import sph2spinor_l as sph2spinor_l
from pyscf.gto.mole import ao_rotation_matrix as ao_rotation_matrix
from pyscf.gto.mole import atom_types as atom_types
from pyscf.gto.mole import format_atom as format_atom
from pyscf.gto.mole import format_basis as format_basis
from pyscf.gto.mole import uncontracted_basis as uncontracted_basis
from pyscf.gto.mole import uncontracted_basis as _uncontracted_basis_uncontract
from pyscf.gto.basis.parse_nwchem import to_general_contraction as _to_general_contraction_contract
from pyscf.gto.basis.parse_nwchem import to_general_contraction as _to_general_contraction_contracted_basis
from pyscf.gto.mole import to_uncontracted_cartesian_basis as to_uncontracted_cartesian_basis
from pyscf.gto.mole import decontract_basis as decontract_basis
from pyscf.gto.mole import format_ecp as format_ecp
from pyscf.gto.mole import format_pseudo as format_pseudo
from pyscf.gto.mole import expand_etb as expand_etb
from pyscf.gto.mole import expand_etbs as expand_etbs
from pyscf.gto.mole import expand_etbs as _expand_etbs_etbs
from pyscf.gto.mole import conc_env as conc_env
from pyscf.gto.mole import conc_mol as conc_mol
from pyscf.gto.mole import intor_cross as intor_cross
from pyscf.gto.mole import make_atm_env as make_atm_env
from pyscf.gto.mole import make_bas_env as make_bas_env
from pyscf.gto.mole import make_env as make_env
from pyscf.gto.mole import make_ecp_env as make_ecp_env
from pyscf.gto.mole import tot_electrons as tot_electrons
from pyscf.gto.mole import copy as copy
from pyscf.gto.mole import pack as pack
from pyscf.gto.mole import unpack as unpack
from pyscf.gto.mole import dumps as dumps
from pyscf.gto.mole import loads as loads
from pyscf.gto.mole import len_spinor as len_spinor
from pyscf.gto.mole import len_cart as len_cart
from pyscf.gto.mole import npgto_nr as npgto_nr
from pyscf.gto.mole import nao_nr as nao_nr
from pyscf.gto.mole import nao_cart as nao_cart
from pyscf.gto.mole import nao_nr_range as nao_nr_range
from pyscf.gto.mole import nao_2c as nao_2c
from pyscf.gto.mole import nao_2c_range as nao_2c_range
from pyscf.gto.mole import ao_loc_nr as ao_loc_nr
from pyscf.gto.mole import ao_loc_2c as ao_loc_2c
from pyscf.gto.mole import time_reversal_map as time_reversal_map
from pyscf.gto.mole import CHECK_GEOM as CHECK_GEOM
from pyscf.gto.mole import classical_coulomb_energy as classical_coulomb_energy
from pyscf.gto.mole import classical_coulomb_energy as _classical_coulomb_energy_energy_nuc
from pyscf.gto.mole import inter_distance as inter_distance
from pyscf.gto.mole import sph_labels as sph_labels
from pyscf.gto.mole import sph_labels as _sph_labels_spheric_labels
from pyscf.gto.mole import sph_labels as _sph_labels_spherical_labels
from pyscf.gto.mole import cart_labels as cart_labels
from pyscf.gto.mole import ao_labels as ao_labels
from pyscf.gto.mole import spinor_labels as spinor_labels
from pyscf.gto.mole import search_ao_label as search_ao_label
from pyscf.gto.mole import search_shell_id as search_shell_id
from pyscf.gto.mole import search_ao_nr as search_ao_nr
from pyscf.gto.mole import search_ao_r as search_ao_r
from pyscf.gto.mole import offset_2c_by_atom as offset_2c_by_atom
from pyscf.gto.mole import aoslice_by_atom as aoslice_by_atom
from pyscf.gto.mole import aoslice_by_atom as _aoslice_by_atom_offset_nr_by_atom
from pyscf.gto.mole import same_basis_set as same_basis_set
from pyscf.gto.mole import same_mol as same_mol
from pyscf.gto.mole import same_mol as _same_mol_is_same_mol
from pyscf.gto.mole import chiral_mol as chiral_mol
from pyscf.gto.mole import inertia_moment as inertia_moment
from pyscf.gto.mole import atom_mass_list as atom_mass_list
from pyscf.gto.mole import condense_to_shell as condense_to_shell
from pyscf.gto.mole import get_overlap_cond as get_overlap_cond
from pyscf.gto.mole import tostring as tostring
from pyscf.gto.mole import tofile as tofile
from pyscf.gto.mole import fromfile as fromfile
from pyscf.gto.mole import fromstring as fromstring
from pyscf.gto.mole import is_au as is_au
from pyscf.gto.mole import MoleBase as MoleBase
from pyscf.gto.mole import Mole as Mole
from pyscf.gto.mole import from_zmatrix as from_zmatrix
from pyscf.gto.mole import from_zmatrix as _from_zmatrix_zmat2cart
from pyscf.gto.mole import from_zmatrix as _from_zmatrix_zmat
from pyscf.gto.mole import cart2zmat as cart2zmat
from pyscf.gto.mole import dyall_nuc_mod as dyall_nuc_mod
from pyscf.gto.mole import filatov_nuc_mod as filatov_nuc_mod
from pyscf.gto.mole import fakemol_for_charges as fakemol_for_charges
from pyscf.gto.mole import fakemol_for_cgtf_charge as fakemol_for_cgtf_charge
from pyscf.gto.mole import classify_ecp_pseudo as classify_ecp_pseudo
from pyscf.gto.mole import bse_predefined_ecp as bse_predefined_ecp
from pyscf.gto.mole import extract_pgto_params as extract_pgto_params
from pyscf.gto.mole import most_diffuse_pgto as most_diffuse_pgto

param = _parameters_param
ELEMENTS_PROTON = _NUC_ELEMENTS_PROTON
cart2j_kappa = _cart2spinor_kappa_cart2j_kappa
cart2j_l = _cart2spinor_l_cart2j_l
uncontract = _uncontracted_basis_uncontract
contract = _to_general_contraction_contract
contracted_basis = _to_general_contraction_contracted_basis
etbs = _expand_etbs_etbs
energy_nuc = _classical_coulomb_energy_energy_nuc
spheric_labels = _sph_labels_spheric_labels
spherical_labels = _sph_labels_spherical_labels
offset_nr_by_atom = _aoslice_by_atom_offset_nr_by_atom
is_same_mol = _same_mol_is_same_mol
zmat2cart = _from_zmatrix_zmat2cart
zmat = _from_zmatrix_zmat
