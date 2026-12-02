"""Model conventions and Hamiltonian for tfim."""
import numpy as np
from scipy.sparse import coo_matrix
from simulations.common.lattice import bonds
from simulations.common.operators import SX, SZ

def tfim(L,g,J=1.,periodic=True):
    states=np.arange(1<<L,dtype=np.int64)
    spin=np.array([1-2*((states>>j)&1) for j in range(L)])
    diagonal=sum(-J*spin[i]*spin[j] for i,j in bonds(L,periodic))
    rows=[states];cols=[states];vals=[diagonal]
    for j in range(L):
        rows.append(states);cols.append(states^(1<<j));vals.append(np.full(len(states),-J*g))
    H=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(len(states),len(states))).tocsr()
    return H
