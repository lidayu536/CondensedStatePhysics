"""Independent analytic and small-system checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    L=8;T=1.7;h=.23;states=np.arange(1<<L);spins=1-2*((states[:,None]>>np.arange(L))&1)
    energy=-np.sum(spins*np.roll(spins,-1,axis=1),axis=1)-h*spins.sum(axis=1)
    direct=np.exp(-energy/T).sum();matrix=np.trace(np.linalg.matrix_power(M.transfer_matrix(T,h=h),L))
    return {'partition_relative_error':close(matrix/direct,1)}
