"""Model conventions and Hamiltonian for ssh."""
import numpy as np


def ssh(cells,t1,t2,staggered=0.):
    H=np.diag(np.tile([staggered,-staggered],cells))
    for j in range(2*cells-1):
        H[j,j+1]=H[j+1,j]=-(t1 if j%2==0 else t2)
    return H
