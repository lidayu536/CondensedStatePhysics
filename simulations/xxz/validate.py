"""Independent analytic and small-system checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    # A single open bond, including the Sz=+-1 triplets.
    eigen=[]
    for n in range(3):eigen.extend(np.linalg.eigvalsh(M.xxz(2,1,nup=n,periodic=False)[0].toarray()))
    close(sorted(eigen),[-.75,.25,.25,.25])
    L=8;one=np.cos(np.arange(1,L+1)*np.pi/(L+1));expected=np.sort(one)[:L//2].sum()
    err=close(ground(M.xxz(L,0,periodic=False)[0]),expected)
    return {'open_XX_free_fermion_energy_error':err}
