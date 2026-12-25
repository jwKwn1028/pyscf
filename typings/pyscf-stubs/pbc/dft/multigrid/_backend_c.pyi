# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any, Sequence
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.pbc.gto.cell

from pyscf import lib as lib
from pyscf.lib import logger as logger

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

libdft: Incomplete
def gradient_gs(f_gs: Incomplete, Gv: Incomplete) -> _Array: ...
def get_gga_vrho_gs(v: Incomplete, v1: Incomplete, Gv: Incomplete, weight: Incomplete, ngrid: Incomplete, fac: Incomplete = ...) -> _Array: ...
def pp_loc_part1_gs(coulG: Incomplete, Gv: Incomplete, G2: Incomplete, G0idx: Incomplete, Z: Incomplete, coords: _ArrayLike, rloc: Incomplete) -> _Array: ...
def build_core_density(atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, mesh: Incomplete, dimension: Incomplete, a: Incomplete, b: Incomplete, max_radius: Incomplete) -> _Array: ...
def int_gauss_charge_v_rs(v_rs: Incomplete, comp: int, atm: _ArrayLike, bas: _ArrayLike, env: _ArrayLike, mesh: Incomplete, dimension: Incomplete, a: Incomplete, b: Incomplete, max_radius: Incomplete) -> _Array: ...
def grid_collocate(xctype: Incomplete, dm: _ArrayLike, task_list: Incomplete, hermi: int, shls_slice: Sequence[int], ao_loc0: Incomplete, ao_loc1: Incomplete, dimension: Incomplete, a: Incomplete, b: Incomplete, ish_atm: Incomplete, ish_bas: Incomplete, ish_env: Incomplete, jsh_atm: Incomplete, jsh_bas: Incomplete, jsh_env: Incomplete, cart: Incomplete) -> RS_Grid: ...
def grid_integrate(xctype: Incomplete, wv: Incomplete, task_list: Incomplete, comp: int, hermi: int, grid_level: Incomplete, shls_slice: Sequence[int], ao_loc0: Incomplete, ao_loc1: Incomplete, dimension: Incomplete, a: Incomplete, b: Incomplete, ish_atm: Incomplete, ish_bas: Incomplete, ish_env: Incomplete, jsh_atm: Incomplete, jsh_bas: Incomplete, jsh_env: Incomplete, cart: Incomplete) -> _Array: ...

class _CGridLevel_Info(Incomplete):
    _fields_: list[Any]

class GridLevel_Info:
    nlevels: Incomplete
    rel_cutoff: Incomplete
    mesh: _Array
    cutoff: _Array
    _this: Incomplete
    def __init__(self, cutoff: float, rel_cutoff: Incomplete, mesh: Incomplete) -> None: ...

class _CRS_Grid(Incomplete):
    _fields_: list[Any]

class RS_Grid:
    nlevels: Incomplete
    gridlevel_info: Incomplete
    _this: Incomplete
    def __init__(self, gridlevel_info: Incomplete, comp: int) -> None: ...
    def __getitem__(self, i: Incomplete) -> Incomplete: ...

class _CPGFPair(Incomplete):
    _fields_: list[Any]

class _CTask(Incomplete):
    _fields_: list[Any]

class _CTaskList(Incomplete):
    _fields_: list[Any]

class TaskList:
    grid_level_method: str
    Ls: _Array
    hermi: Incomplete
    nlevels: Incomplete
    gridlevel_info: Incomplete
    _this: Incomplete
    def __init__(self, cell: pyscf.pbc.gto.cell.Cell, gridlevel_info: Incomplete, cell1: Incomplete = ..., Ls: _ArrayLike | None = ..., hermi: int = ..., precision: float | None = ...) -> None: ...
    @property
    def ntasks(self) -> list[Any]: ...
