"""Model conventions and Hamiltonian for xy_2d."""
import numpy as np


def xy_energy(theta,J=1.):
    return J*float(np.sum(1-np.cos(np.diff(theta,axis=0)))+np.sum(1-np.cos(np.diff(theta,axis=1))))


def wrap(angle):return (angle+np.pi)%(2*np.pi)-np.pi


def vorticity(theta):
    dx=wrap(np.diff(theta,axis=1));dy=wrap(np.diff(theta,axis=0))
    return (dx[:-1]+dy[:,1:]-dx[1:]-dy[:,:-1])/(2*np.pi)
