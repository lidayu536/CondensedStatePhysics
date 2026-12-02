"""Model conventions and Hamiltonian for qwz."""
import numpy as np
from simulations.common.operators import SX, SY, SZ, lower_states
from simulations.common.topology import chern_states

def qwz_d(kx,ky,m):
    return np.stack(np.broadcast_arrays(np.sin(kx),np.sin(ky),m+np.cos(kx)+np.cos(ky)),axis=-1)


def qwz_chern(m,N=41):
    if min(abs(m-c) for c in (-2,0,2))<1e-9:raise ValueError('Chern number undefined at a closing gap.')
    k=np.linspace(-np.pi,np.pi,N,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij')
    d=qwz_d(kx,ky,m)
    return chern_states(lower_states(d))[0]


def qwz_strip(kx,m,width=24):
    onsite=np.sin(kx)*SX+(m+np.cos(kx))*SZ
    forward=(SZ-1j*SY)/2
    H=np.kron(np.eye(width),onsite)
    for j in range(width-1):
        H[2*j:2*j+2,2*j+2:2*j+4]=forward
        H[2*j+2:2*j+4,2*j:2*j+2]=forward.conj().T
    return H
