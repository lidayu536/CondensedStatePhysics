"""Open Anderson chain with uniform independent onsite disorder."""
import numpy as np

def hamiltonian_diagonals(L,W,rng,t=1.):
    """Onsite entries and nearest-neighbor hopping, no wraparound bond."""
    return rng.uniform(-W/2,W/2,L),-t*np.ones(L-1)

def inverse_participation_ratio(vectors):
    """One normalized eigenvector per column."""
    return np.sum(np.abs(vectors)**4,axis=0)
