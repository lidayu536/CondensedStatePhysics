"""Bounded sparse/dense eigensolvers with deterministic initialization."""
import numpy as np
from scipy.sparse.linalg import eigsh

def low_eigensystem(H,count=3):
    if H.shape[0]<=32:
        values,vectors=np.linalg.eigh(H.toarray() if hasattr(H,'toarray') else H)
        return values[:count],vectors[:,:count]
    values,vectors=eigsh(H,k=count,which='SA',tol=1e-11,v0=np.random.default_rng(137).normal(size=H.shape[0]))
    order=np.argsort(values)
    return values[order],vectors[:,order]
