"""Independent analytic, symmetry or finite-size checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    values=[M.qwz_chern(m,41) for m in (-3,-1,1,3)];close(values,[0,1,-1,0])
    k=np.linspace(-np.pi,np.pi,101,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');d=M.qwz_d(kx,ky,-1);u=M.lower_states(d)
    rng=np.random.default_rng(17);phase=np.exp(1j*rng.uniform(-np.pi,np.pi,size=u.shape[:-1]));c0=M.chern_states(u)[0];c1=M.chern_states(u*phase[...,None])[0];close(c0,c1)
    dx=np.stack([np.cos(kx),np.zeros_like(kx),-np.sin(kx)],axis=-1);dy=np.stack([np.zeros_like(ky),np.cos(ky),-np.sin(ky)],axis=-1)
    curvature=np.sum(d*np.cross(dx,dy),axis=-1)/(2*np.linalg.norm(d,axis=-1)**3);integral=curvature.mean()*2*np.pi;close(integral,1,1e-6)
    rejected=0
    for mass in (-2,0,2):
        try:M.qwz_chern(mass)
        except ValueError:rejected+=1
    assert rejected==3
    return {'qwz_chern_values':values,'random_gauge_error':float(abs(c0-c1)),'curvature_integral':float(integral)}
