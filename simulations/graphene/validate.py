"""Independent analytic, symmetry or finite-size checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    close(abs(M.graphene_f(np.zeros(2))),3);close(abs(M.graphene_f(M.KPOINT)),0);close(abs(M.graphene_f(M.MPOINT)),1)
    q=1e-6;slope=abs(M.graphene_f(M.KPOINT+np.array([q,0])))/q;close(slope,1.5,1e-5)
    rng=np.random.default_rng(13);k=rng.normal(size=(10,2));close(abs(M.graphene_f(k)),abs(M.graphene_f(k,True)))
    close(M.graphene_f(k,True),M.graphene_f(k+M.B[0],True))
    return {'Dirac_cut_slope':float(slope)}
