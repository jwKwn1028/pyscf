# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
import numpy as np
from _typeshed import Incomplete
from numpy.typing import ArrayLike, NDArray
from typing_extensions import TypeAlias
import pyscf.lib.logger

from pyscf import lib as lib
from pyscf.dft.xc.utils import remove_dup as remove_dup
from pyscf.dft.xc.utils import format_xc_code as format_xc_code
from pyscf.dft import xc_deriv as xc_deriv

_Array: TypeAlias = NDArray[Any]
_ArrayLike: TypeAlias = ArrayLike

_itrf: Incomplete
__version__: Incomplete
def print_XC_CODES() -> None: ...
XC: Incomplete
XC_CODES: Incomplete
XC_ALIAS: Incomplete
HYB_XC: Incomplete
RSH_XC: Incomplete
MAX_DERIV_ORDER: int
VV10_XC: Incomplete
NLC_MIN_ID: int
def _assert_no_nlc_placeholder(xc_code: str | int | np.integer[Any], fn_facs: Incomplete) -> None: ...
def xc_type(xc_code: str | int | np.integer[Any]) -> str: ...
def is_lda(xc_code: str | int | np.integer[Any]) -> bool: ...
def is_hybrid_xc(xc_code: str | int | np.integer[Any]) -> bool: ...
def is_meta_gga(xc_code: str | int | np.integer[Any]) -> bool: ...
def is_gga(xc_code: str | int | np.integer[Any]) -> bool: ...
def is_nlc(xc_code: str | int | np.integer[Any]) -> bool: ...
def nlc_coeff(xc_code: str | int | np.integer[Any]) -> list[Any]: ...
def rsh_coeff(xc_code: str | int | np.integer[Any]) -> tuple[float, float, float]: ...
def max_deriv_order(xc_code: str | int | np.integer[Any]) -> int: ...
def test_deriv_order(xc_code: str | int | np.integer[Any], deriv: int, raise_error: bool = ...) -> bool: ...
def hybrid_coeff(xc_code: str | int | np.integer[Any], spin: int = ...) -> float: ...
def parse_xc_name(xc_name: str) -> tuple[int, int]: ...
def parse_xc(description: str) -> tuple[tuple[float, float, float], list[Any]]: ...
_NAME_WITH_DASH: Incomplete
XC_D0: int
XC_D1: int
XC_D2: int
XC_D3: int
XC_D4: int
XC_D00: int
XC_D10: int
XC_D01: int
XC_D20: int
XC_D11: int
XC_D02: int
XC_D30: int
XC_D21: int
XC_D12: int
XC_D03: int
XC_D40: int
XC_D31: int
XC_D22: int
XC_D13: int
XC_D04: int
XC_D000: int
XC_D100: int
XC_D010: int
XC_D001: int
XC_D200: int
XC_D110: int
XC_D101: int
XC_D020: int
XC_D011: int
XC_D002: int
XC_D300: int
XC_D210: int
XC_D201: int
XC_D120: int
XC_D111: int
XC_D102: int
XC_D030: int
XC_D021: int
XC_D012: int
XC_D003: int
XC_D400: int
XC_D310: int
XC_D301: int
XC_D220: int
XC_D211: int
XC_D202: int
XC_D130: int
XC_D121: int
XC_D112: int
XC_D103: int
XC_D040: int
XC_D031: int
XC_D022: int
XC_D013: int
XC_D004: int
XC_D00000: int
XC_D10000: int
XC_D01000: int
XC_D00100: int
XC_D00010: int
XC_D00001: int
XC_D20000: int
XC_D11000: int
XC_D10100: int
XC_D10010: int
XC_D10001: int
XC_D02000: int
XC_D01100: int
XC_D01010: int
XC_D01001: int
XC_D00200: int
XC_D00110: int
XC_D00101: int
XC_D00020: int
XC_D00011: int
XC_D00002: int
XC_D30000: int
XC_D21000: int
XC_D20100: int
XC_D20010: int
XC_D20001: int
XC_D12000: int
XC_D11100: int
XC_D11010: int
XC_D11001: int
XC_D10200: int
XC_D10110: int
XC_D10101: int
XC_D10020: int
XC_D10011: int
XC_D10002: int
XC_D03000: int
XC_D02100: int
XC_D02010: int
XC_D02001: int
XC_D01200: int
XC_D01110: int
XC_D01101: int
XC_D01020: int
XC_D01011: int
XC_D01002: int
XC_D00300: int
XC_D00210: int
XC_D00201: int
XC_D00120: int
XC_D00111: int
XC_D00102: int
XC_D00030: int
XC_D00021: int
XC_D00012: int
XC_D00003: int
XC_D40000: int
XC_D31000: int
XC_D30100: int
XC_D30010: int
XC_D30001: int
XC_D22000: int
XC_D21100: int
XC_D21010: int
XC_D21001: int
XC_D20200: int
XC_D20110: int
XC_D20101: int
XC_D20020: int
XC_D20011: int
XC_D20002: int
XC_D13000: int
XC_D12100: int
XC_D12010: int
XC_D12001: int
XC_D11200: int
XC_D11110: int
XC_D11101: int
XC_D11020: int
XC_D11011: int
XC_D11002: int
XC_D10300: int
XC_D10210: int
XC_D10201: int
XC_D10120: int
XC_D10111: int
XC_D10102: int
XC_D10030: int
XC_D10021: int
XC_D10012: int
XC_D10003: int
XC_D04000: int
XC_D03100: int
XC_D03010: int
XC_D03001: int
XC_D02200: int
XC_D02110: int
XC_D02101: int
XC_D02020: int
XC_D02011: int
XC_D02002: int
XC_D01300: int
XC_D01210: int
XC_D01201: int
XC_D01120: int
XC_D01111: int
XC_D01102: int
XC_D01030: int
XC_D01021: int
XC_D01012: int
XC_D01003: int
XC_D00400: int
XC_D00310: int
XC_D00301: int
XC_D00220: int
XC_D00211: int
XC_D00202: int
XC_D00130: int
XC_D00121: int
XC_D00112: int
XC_D00103: int
XC_D00040: int
XC_D00031: int
XC_D00022: int
XC_D00013: int
XC_D00004: int
XC_D0000000: int
XC_D1000000: int
XC_D0100000: int
XC_D0010000: int
XC_D0001000: int
XC_D0000100: int
XC_D0000010: int
XC_D0000001: int
XC_D2000000: int
XC_D1100000: int
XC_D1010000: int
XC_D1001000: int
XC_D1000100: int
XC_D1000010: int
XC_D1000001: int
XC_D0200000: int
XC_D0110000: int
XC_D0101000: int
XC_D0100100: int
XC_D0100010: int
XC_D0100001: int
XC_D0020000: int
XC_D0011000: int
XC_D0010100: int
XC_D0010010: int
XC_D0010001: int
XC_D0002000: int
XC_D0001100: int
XC_D0001010: int
XC_D0001001: int
XC_D0000200: int
XC_D0000110: int
XC_D0000101: int
XC_D0000020: int
XC_D0000011: int
XC_D0000002: int
XC_D3000000: int
XC_D2100000: int
XC_D2010000: int
XC_D2001000: int
XC_D2000100: int
XC_D2000010: int
XC_D2000001: int
XC_D1200000: int
XC_D1110000: int
XC_D1101000: int
XC_D1100100: int
XC_D1100010: int
XC_D1100001: int
XC_D1020000: int
XC_D1011000: int
XC_D1010100: int
XC_D1010010: int
XC_D1010001: int
XC_D1002000: int
XC_D1001100: int
XC_D1001010: int
XC_D1001001: int
XC_D1000200: int
XC_D1000110: int
XC_D1000101: int
XC_D1000020: int
XC_D1000011: int
XC_D1000002: int
XC_D0300000: int
XC_D0210000: int
XC_D0201000: int
XC_D0200100: int
XC_D0200010: int
XC_D0200001: int
XC_D0120000: int
XC_D0111000: int
XC_D0110100: int
XC_D0110010: int
XC_D0110001: int
XC_D0102000: int
XC_D0101100: int
XC_D0101010: int
XC_D0101001: int
XC_D0100200: int
XC_D0100110: int
XC_D0100101: int
XC_D0100020: int
XC_D0100011: int
XC_D0100002: int
XC_D0030000: int
XC_D0021000: int
XC_D0020100: int
XC_D0020010: int
XC_D0020001: int
XC_D0012000: int
XC_D0011100: int
XC_D0011010: int
XC_D0011001: int
XC_D0010200: int
XC_D0010110: int
XC_D0010101: int
XC_D0010020: int
XC_D0010011: int
XC_D0010002: int
XC_D0003000: int
XC_D0002100: int
XC_D0002010: int
XC_D0002001: int
XC_D0001200: int
XC_D0001110: int
XC_D0001101: int
XC_D0001020: int
XC_D0001011: int
XC_D0001002: int
XC_D0000300: int
XC_D0000210: int
XC_D0000201: int
XC_D0000120: int
XC_D0000111: int
XC_D0000102: int
XC_D0000030: int
XC_D0000021: int
XC_D0000012: int
XC_D0000003: int
def eval_xc(xc_code: str | int | np.integer[Any], rho: _ArrayLike, spin: int = ..., relativity: int | bool = ..., deriv: int = ..., omega: float | None = ..., verbose: int | pyscf.lib.logger.Logger | None = ...) -> tuple[_Array, tuple[_Array, ...] | None, tuple[_Array, ...] | None, tuple[_Array, ...] | None]: ...
def eval_xc1(xc_code: str | int | np.integer[Any], rho: _ArrayLike, spin: int = ..., deriv: int = ..., omega: float | None = ...) -> _Array: ...
def eval_xc_eff(xc_code: str | int | np.integer[Any], rho: _ArrayLike, deriv: int = ..., omega: float | None = ..., spin: int | None = ...) -> _Array: ...
def define_xc_(ni: Incomplete, description: str, xctype: str = ..., hyb: float = ..., rsh: Incomplete = ...) -> Incomplete: ...
def define_xc(ni: Incomplete, description: str, xctype: str = ..., hyb: float = ..., rsh: Incomplete = ...) -> Incomplete: ...
