# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from _typeshed import Incomplete

from pyscf.md import integrators as integrators
from pyscf.md import distributions as distributions
from pyscf.md.integrators import VelocityVerlet as _VelocityVerlet_NVE

SEED: Incomplete
rng: Incomplete
def set_seed(seed: Incomplete) -> None: ...
NVE = _VelocityVerlet_NVE
