"""Shared honeycomb geometry, bond length aCC=1."""
import numpy as np

DELTA=np.array([[0.,-1.],[np.sqrt(3)/2,.5],[-np.sqrt(3)/2,.5]])
A1=DELTA[1]-DELTA[0];A2=DELTA[2]-DELTA[0]
B=2*np.pi*np.linalg.inv(np.array([A1,A2])).T
KPOINT=np.array([4*np.pi/(3*np.sqrt(3)),0.])
MPOINT=(B[0]+B[1])/2
NNN=np.array([DELTA[1]-DELTA[2],DELTA[2]-DELTA[0],DELTA[0]-DELTA[1]])

def graphene_f(k,periodic_gauge=False):
    vectors=np.array([[0.,0.],A1,A2]) if periodic_gauge else DELTA
    return np.exp(1j*np.einsum('...d,vd->...v',k,vectors)).sum(axis=-1)
