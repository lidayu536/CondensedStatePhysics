"""Model conventions and Hamiltonian for hubbard."""
import numpy as np
from scipy.sparse import coo_matrix
from simulations.common.lattice import bonds, bit_basis, hop

def hubbard(L,U,nup,ndown,t=1.,periodic=True):
    basis=[up|(down<<L) for up in bit_basis(L,nup) for down in bit_basis(L,ndown)]
    index={s:i for i,s in enumerate(basis)}
    rows=[];cols=[];vals=[];mask=(1<<L)-1
    for col,s in enumerate(basis):
        rows.append(col);cols.append(col);vals.append(U*((s&mask)&(s>>L)).bit_count())
        for i,j in bonds(L,periodic):
            for offset in (0,L):
                for source,target in ((i+offset,j+offset),(j+offset,i+offset)):
                    result=hop(s,source,target)
                    if result is not None:
                        new,sign=result;rows.append(index[new]);cols.append(col);vals.append(-t*sign)
    return coo_matrix((vals,(rows,cols)),shape=(len(basis),len(basis))).tocsr(),basis
