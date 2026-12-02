"""Model conventions and Hamiltonian for haldane."""
import numpy as np
from simulations.common.honeycomb import B, NNN, graphene_f
from simulations.common.operators import lower_states
from simulations.common.topology import chern_states

def haldane_d(k,M=0.,t2=.15,phi=np.pi/2,t1=1.):
    f=t1*graphene_f(k,periodic_gauge=True)
    mass=M-2*t2*np.sin(phi)*np.sin(np.einsum('...d,vd->...v',k,NNN)).sum(axis=-1)
    return np.stack([-f.real,f.imag,mass],axis=-1)


def haldane_chern(M,N=39,t2=.15,phi=np.pi/2,t1=1.,gap_tolerance=1e-9):
    masses=[M+3*np.sqrt(3)*t2*np.sin(phi),M-3*np.sqrt(3)*t2*np.sin(phi)]
    if min(abs(v) for v in masses)<gap_tolerance:raise ValueError('Chern number undefined at a closing gap.')
    u=np.arange(N)/N;uv=np.stack(np.meshgrid(u,u,indexing='ij'),axis=-1)
    k=uv[...,0,None]*B[0]+uv[...,1,None]*B[1]
    return chern_states(lower_states(haldane_d(k,M,t2,phi,t1=t1)))[0]
