"""Independent analytic and small-system checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    errors=[]
    for u in (0,2,8):
        h,b=M.hubbard(2,u,1,1,periodic=False);close(h.toarray(),h.toarray().T)
        errors.append(close(ground(h),(u-np.sqrt(u*u+16))/2))
    close(ground(M.hubbard(6,0,3,3)[0]),-8)
    eplus=ground(M.hubbard(6,0,4,3)[0]);eminus=ground(M.hubbard(6,0,3,2)[0]);close(eplus+eminus+16,2)
    return {'max_dimer_energy_error':max(errors),'free_ring_charge_cost':eplus+eminus+16}
