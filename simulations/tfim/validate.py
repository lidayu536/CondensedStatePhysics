"""Independent analytic and small-system checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    L=4;g=.7
    def local(op,j):
        result=np.array([[1.]])
        for k in range(L):result=np.kron(result,op if k==j else np.eye(2))
        return result
    exact=np.zeros((1<<L,1<<L),complex)
    for j in range(L):exact-=local(M.SZ,j)@local(M.SZ,(j+1)%L)+g*local(M.SX,j)
    bit=M.tfim(L,g).toarray();close(bit,exact)
    close(ground(M.tfim(6,0)),-6)
    k=(2*np.arange(6)+1)*np.pi/6;known=-np.sqrt(2-2*np.cos(k)).sum();err=close(ground(M.tfim(6,1)),known)
    return {'Pauli_kronecker_matrix_error':close(bit,exact),'critical_finite_energy_error':err}
