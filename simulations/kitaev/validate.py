"""Independent analytic and small-system checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    L=12;h=M.kitaev(L,.4);swap=np.block([[np.zeros((L,L)),np.eye(L)],[np.eye(L),np.zeros((L,L))]])
    herm=close(h,h.conj().T);ph=close(swap@h.conj()@swap,-h);e=np.linalg.eigvalsh(h);close(e,-e[::-1])
    exact=np.linalg.eigvalsh(M.kitaev(L,0,delta=1));close(np.sort(abs(exact)),np.r_[0,0,np.full(2*L-2,2)])
    return {'hermiticity_error':herm,'particle_hole_error':ph}
