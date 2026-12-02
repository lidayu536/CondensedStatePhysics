"""Model conventions and Hamiltonian for graphene."""
import numpy as np
from simulations.common.honeycomb import DELTA, A1, A2, B, KPOINT, MPOINT, graphene_f


def energy(k,t,mass,bond_length,hopping_ratios):
    phase=np.exp(1j*np.einsum('...d,vd->...v',np.asarray(k)*bond_length,DELTA))
    structure=(phase*np.asarray(hopping_ratios)).sum(axis=-1)
    return np.sqrt(t*t*abs(structure)**2+mass*mass)
