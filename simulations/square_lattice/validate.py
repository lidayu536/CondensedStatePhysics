"""Independent analytic, symmetry or finite-size checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    close(M.square_band(0,0),-4);close(M.square_band(np.pi,np.pi),4);close(M.square_band(np.pi,0),0)
    k=np.linspace(-np.pi,np.pi,64,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij')
    e=M.square_band(kx,ky);close(e,M.square_band(ky,kx))
    hist,edges=np.histogram(e,bins=64,density=True)
    return {'DOS_integral_error':close(np.sum(hist*np.diff(edges)),1)}
