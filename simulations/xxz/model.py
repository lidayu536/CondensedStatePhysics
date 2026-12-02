"""Model conventions and Hamiltonian for xxz."""
import numpy as np
from scipy.sparse import coo_matrix
from simulations.common.lattice import bonds, bit_basis

def xxz(L,delta,nup=None,periodic=True,J=1.):
    basis=bit_basis(L,L//2 if nup is None else nup)
    index={s:i for i,s in enumerate(basis)}
    rows=[];cols=[];vals=[]
    for col,s in enumerate(basis):
        diagonal=0.
        for i,j in bonds(L,periodic):
            zi=.5-((s>>i)&1);zj=.5-((s>>j)&1)
            diagonal+=J*delta*zi*zj
            if ((s>>i)&1)!=((s>>j)&1):
                rows.append(index[s^(1<<i)^(1<<j)]);cols.append(col);vals.append(J/2)
        rows.append(col);cols.append(col);vals.append(diagonal)
    return coo_matrix((vals,(rows,cols)),shape=(len(basis),len(basis))).tocsr(),basis
