"""Pauli matrices and generic two-band eigensystems."""
import numpy as np

SX=np.array([[0,1],[1,0]],dtype=complex)
SY=np.array([[0,-1j],[1j,0]],dtype=complex)
SZ=np.diag([1.,-1.]).astype(complex)


def two_band(d):
    return d[...,0,None,None]*SX+d[...,1,None,None]*SY+d[...,2,None,None]*SZ


def lower_states(d):
    return np.linalg.eigh(two_band(d))[1][...,0]
