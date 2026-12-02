"""Model conventions and Hamiltonian for xy_chain."""
import numpy as np
from scipy.sparse import coo_matrix


def xy_spin(L,gamma,h=.3,J=1.):
    """Open anisotropic XY chain, S=sigma/2, full spin basis."""
    basis=np.arange(1<<L);rows=[];cols=[];values=[]
    for col,s in enumerate(basis):
        zsum=sum(.5-((int(s)>>j)&1) for j in range(L))
        rows.append(col);cols.append(col);values.append(-h*zsum)
        for j in range(L-1):
            same=((int(s)>>j)&1)==((int(s)>>(j+1))&1)
            rows.append(int(s)^(1<<j)^(1<<(j+1)));cols.append(col);values.append(J*gamma/2 if same else J/2)
    return coo_matrix((values,(rows,cols)),shape=(len(basis),len(basis))).tocsr()


def xy_bdg(L,gamma,h=.3,J=1.):
    """Open XY Jordan-Wigner matrix; particles first, then holes."""
    normal=np.diag(np.full(L,-h,dtype=float))
    pairing=np.zeros((L,L))
    for j in range(L-1):
        normal[j,j+1]=normal[j+1,j]=J/2
        pairing[j,j+1]=J*gamma/2
        pairing[j+1,j]=-J*gamma/2
    return np.block([[normal,pairing],[-pairing,-normal.T]])
