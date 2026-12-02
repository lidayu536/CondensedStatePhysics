"""Independent analytic, symmetry or finite-size checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    from scipy.linalg import eigh_tridiagonal
    diagonal,hopping=M.hamiltonian_diagonals(12,0,np.random.default_rng(17))
    energy,vectors=eigh_tridiagonal(diagonal,hopping)
    err=close(energy,np.sort(-2*np.cos(np.arange(1,13)*np.pi/13)))
    close(np.sum(abs(vectors)**2,axis=0),1)
    ipr=M.inverse_participation_ratio(vectors)
    assert np.all(ipr>=1/12-1e-12) and np.all(ipr<=1)
    onsite,_=M.hamiltonian_diagonals(100,2,np.random.default_rng(19))
    assert np.all(abs(onsite)<=1)
    return {'clean_open_chain_spectrum_error':err}
