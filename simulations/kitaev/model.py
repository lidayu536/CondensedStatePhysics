"""Model conventions and Hamiltonian for kitaev."""
import numpy as np


def kitaev(L,mu,t=1.,delta=.7,periodic=False):
    h=np.diag(np.full(L,-mu,dtype=float))
    pairing=np.zeros((L,L))
    for j in range(L-1):
        h[j,j+1]=h[j+1,j]=-t
        pairing[j,j+1]=delta;pairing[j+1,j]=-delta
    if periodic:
        h[-1,0]=h[0,-1]=-t
        pairing[-1,0]=delta;pairing[0,-1]=-delta
    # Nambu order (c_0,...,c_{L-1},c_0^dagger,...,c_{L-1}^dagger).
    return np.block([[h,pairing],[-pairing,-h.T]])
