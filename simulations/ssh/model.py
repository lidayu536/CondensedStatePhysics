"""Model conventions and Hamiltonian for ssh."""
import numpy as np


def ssh(cells,t1,t2,staggered=0.,periodic=False):
    H=np.diag(np.tile([float(staggered),-float(staggered)],cells))
    for j in range(2*cells-1):
        H[j,j+1]=H[j+1,j]=-(t1 if j%2==0 else t2)
    if periodic:H[0,-1]=H[-1,0]=-t2
    return H
