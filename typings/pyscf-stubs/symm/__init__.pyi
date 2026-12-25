# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from pyscf.symm import param as param
from pyscf.symm import geom as geom
from pyscf.symm import basis as basis
from pyscf.symm import cg as cg
from pyscf.gto import mole as mole
from pyscf.lib.numpy_helper import norm as norm
from pyscf.lib import logger as logger
from pyscf.lib.exceptions import PointGroupSymmetryError as PointGroupSymmetryError
from pyscf.symm.param import OPERATOR_TABLE as OPERATOR_TABLE
from pyscf.symm.geom import TOLERANCE as TOLERANCE
from pyscf.symm.geom import parallel_vectors as parallel_vectors
from pyscf.symm.geom import argsort_coords as argsort_coords
from pyscf.symm.geom import sort_coords as sort_coords
from pyscf.symm.geom import rotation_mat as rotation_mat
from pyscf.symm.geom import householder as householder
from pyscf.symm.geom import closest_axes as closest_axes
from pyscf.symm.geom import alias_axes as alias_axes
from pyscf.symm.geom import detect_symm as detect_symm
from pyscf.symm.geom import get_subgroup as get_subgroup
from pyscf.symm.geom import get_subgroup as _get_subgroup_subgroup
from pyscf.symm.geom import as_subgroup as as_subgroup
from pyscf.symm.geom import symm_ops as symm_ops
from pyscf.symm.geom import symm_identical_atoms as symm_identical_atoms
from pyscf.symm.geom import check_symm as check_symm
from pyscf.symm.geom import check_symm as _check_symm_check_given_symm
from pyscf.symm.geom import shift_atom as shift_atom
from pyscf.symm.geom import is_identical_geometry as is_identical_geometry
from pyscf.symm.geom import casimir_tensors as casimir_tensors
from pyscf.symm.geom import RotationAxisNotFound as RotationAxisNotFound
from pyscf.symm.geom import SymmSys as SymmSys
from pyscf.symm.basis import tot_parity_odd as tot_parity_odd
from pyscf.symm.basis import symm_adapted_basis as symm_adapted_basis
from pyscf.symm.basis import dump_symm_adapted_basis as dump_symm_adapted_basis
from pyscf.symm.basis import symmetrize_matrix as symmetrize_matrix
from pyscf.symm.basis import linearmole_symm_descent as linearmole_symm_descent
from pyscf.symm.basis import linearmole_irrep_symb2id as linearmole_irrep_symb2id
from pyscf.symm.basis import linearmole_irrep_id2symb as linearmole_irrep_id2symb
from pyscf.symm.basis import linearmole_symm_adapted_basis as linearmole_symm_adapted_basis
from pyscf.symm.basis import so3_irrep_symb2id as so3_irrep_symb2id
from pyscf.symm.basis import so3_irrep_id2symb as so3_irrep_id2symb
from pyscf import lib as lib
from pyscf.symm.addons import MULTI_IRREPS as MULTI_IRREPS
from pyscf.symm.addons import label_orb_symm as label_orb_symm
from pyscf.symm.addons import symmetrize_orb as symmetrize_orb
from pyscf.symm.addons import find_symmetric_mo as find_symmetric_mo
from pyscf.symm.addons import symmetrize_space as symmetrize_space
from pyscf.symm.addons import symmetrize_multidim as symmetrize_multidim
from pyscf.symm.addons import std_symb as std_symb
from pyscf.symm.addons import irrep_name2id as irrep_name2id
from pyscf.symm.addons import irrep_id2name as irrep_id2name
from pyscf.symm.addons import irrep_name as irrep_name
from pyscf.symm.addons import route as route
from pyscf.symm.addons import eigh as eigh
from pyscf.symm.addons import direct_prod as direct_prod

subgroup = _get_subgroup_subgroup
check_given_symm = _check_symm_check_given_symm
