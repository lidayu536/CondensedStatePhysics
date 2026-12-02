"""Model conventions and Hamiltonian for ising_1d."""
import numpy as np


def transfer_matrix(T,J=1.,h=0.):
    spins=np.array([1.,-1.])
    return np.exp((J*np.outer(spins,spins)+h*(spins[:,None]+spins[None,:])/2)/T)
