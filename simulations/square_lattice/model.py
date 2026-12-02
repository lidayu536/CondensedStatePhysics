"""Model conventions and Hamiltonian for square_lattice."""
import numpy as np


def square_band(kx,ky,t=1.,tp=0.):
    return -2*t*(np.cos(kx)+np.cos(ky))-4*tp*np.cos(kx)*np.cos(ky)
