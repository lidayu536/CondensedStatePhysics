"""Gauge-invariant overlap links; A=i<u|grad u>."""
import numpy as np

def chern_states(u):
    linkx=np.sum(u.conj()*np.roll(u,-1,axis=0),axis=-1)
    linky=np.sum(u.conj()*np.roll(u,-1,axis=1),axis=-1)
    if min(np.min(np.abs(linkx)),np.min(np.abs(linky)))<1e-10:
        raise ValueError('Vanishing overlap: refine mesh or check the gap.')
    ux=linkx/np.abs(linkx);uy=linky/np.abs(linky)
    product=ux*np.roll(uy,-1,axis=0)*np.roll(ux,-1,axis=1).conj()*uy.conj()
    # Overlap links carry -A for the A=i<u|grad u> convention.
    flux=-np.angle(product)
    return float(flux.sum()/(2*np.pi)),flux
