# Generated statically by tools/static_stubs.py from PySCF 2.15.0. Do not edit:
# put corrections in tools/stub_overrides.toml and generate again.

from typing import Any
from _typeshed import Incomplete
from numpy.typing import NDArray
from typing_extensions import TypeAlias

_Array: TypeAlias = NDArray[Any]

def davidson_nosymm(matvec: Incomplete, size: Incomplete, nroots: int, Adiag: Incomplete = ...) -> tuple[_Array, _Array]: ...
VERBOSE: bool

class Arnoldi:
    preCon: Incomplete
    converged: bool
    totalIter: Incomplete
    iteration: Incomplete
    x0: Incomplete
    tol: Incomplete
    maxOuterLoop: Incomplete
    maxM: Incomplete
    nEigen: Incomplete
    size: Incomplete
    matrMultiply: Incomplete
    currentSize: Incomplete
    deflated: Incomplete
    ciEig: Incomplete
    cvEig: Incomplete
    resnorm: float
    dres: Incomplete
    Avlist: _Array
    cAv: Incomplete
    cv: Incomplete
    vlist: _Array
    res: Incomplete
    Ax: _Array
    outevecs: _Array
    outeigs: _Array
    deigs: _Array
    oldeigs: _Array
    evecs: _Array
    eigs: _Array
    nConv: _Array
    dgks: _Array
    sol: _Array
    subH: _Array
    def __init__(self, matr_multiply: Incomplete, xStart: Incomplete, inPreCon: Incomplete, nroots: int = ..., tol: float = ...) -> None: ...
    def solve(self) -> tuple[_Array, _Array]: ...
    def allocateVecs(self) -> None: ...
    def guessInitial(self) -> None: ...
    def hMult(self) -> None: ...
    def push_Av(self) -> None: ...
    def constructSubspace(self) -> None: ...
    def solveSubspace(self) -> None: ...
    def constructAllSolV(self) -> None: ...
    def constructSol(self) -> None: ...
    def constructSolV(self) -> None: ...
    def constructSolAv(self) -> None: ...
    def computeResidual(self) -> None: ...
    def updateVecs(self) -> None: ...
    def checkConvergence(self) -> None: ...
    def gramSchmidtCurrentVec(self, northo: Incomplete) -> None: ...
    def checkDeflate(self) -> None: ...
    def constructDeflatedSub(self) -> None: ...
