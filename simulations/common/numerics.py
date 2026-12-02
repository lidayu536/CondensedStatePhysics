"""Bounded sparse/dense eigensolvers with deterministic initialization."""
import numpy as np
from scipy.sparse.linalg import eigsh
from scipy.sparse import issparse,diags

def low_eigensystem(H,count=3,tol=1e-11,seed=137,dense_cutoff=32,maxiter=None):
    if not np.issubdtype(H.dtype,np.inexact):H=H.astype(float)
    if not 1<=count<=H.shape[0]:raise ValueError('Eigenvalue count outside matrix dimension')
    if issparse(H):
        # Exact decoupled limits include isolated zero levels; no iterative solve is needed.
        diagonal=H.diagonal();offdiag=H-diags(diagonal);offdiag.eliminate_zeros()
        if offdiag.nnz==0:
            indices=np.argsort(diagonal.real)[:count]
            vectors=np.zeros((H.shape[0],count),dtype=H.dtype)
            vectors[indices,np.arange(count)]=1
            return diagonal[indices].real,vectors
    if H.shape[0]<=dense_cutoff or count>=H.shape[0]-1:
        values,vectors=np.linalg.eigh(H.toarray() if hasattr(H,'toarray') else H)
        return values[:count],vectors[:,:count]
    values,vectors=eigsh(H,k=count,which='SA',tol=tol,maxiter=maxiter,v0=np.random.default_rng(seed).normal(size=H.shape[0]))
    order=np.argsort(values)
    return values[order],vectors[:,order]
