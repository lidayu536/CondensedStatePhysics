"""Model conventions and Hamiltonian for kitaev."""
import numpy as np


def kitaev(L,mu,t=1.,delta=.7):
    h=np.diag(np.full(L,-mu))
    pairing=np.zeros((L,L))
    for j in range(L-1):
        h[j,j+1]=h[j+1,j]=-t
        pairing[j,j+1]=delta;pairing[j+1,j]=-delta
    # Nambu order (c_0,...,c_{L-1},c_0^dagger,...,c_{L-1}^dagger).
    return np.block([[h,pairing],[-pairing,-h.T]])
