"""Model conventions and Hamiltonian for qwz."""
import numpy as np
from simulations.common.operators import SX, SY, SZ, lower_states
from simulations.common.topology import chern_states

def qwz_d(kx,ky,m,t=1.):
    return np.stack(np.broadcast_arrays(t*np.sin(kx),t*np.sin(ky),m+t*(np.cos(kx)+np.cos(ky))),axis=-1)


def qwz_chern(m,N=41,t=1.,gap_tolerance=1e-9):
    if min(abs(m-c) for c in (-2*t,0,2*t))<gap_tolerance:raise ValueError('Chern number undefined at a closing gap.')
    k=np.linspace(-np.pi,np.pi,N,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij')
    d=qwz_d(kx,ky,m,t=t)
    return chern_states(lower_states(d))[0]


def qwz_strip(kx,m,width=24,t=1.):
    onsite=t*np.sin(kx)*SX+(m+t*np.cos(kx))*SZ
    forward=t*(SZ-1j*SY)/2
    H=np.kron(np.eye(width),onsite)
    for j in range(width-1):
        H[2*j:2*j+2,2*j+2:2*j+4]=forward
        H[2*j+2:2*j+4,2*j:2*j+2]=forward.conj().T
    return H
