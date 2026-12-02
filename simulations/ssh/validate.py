"""Independent analytic and small-system checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    close(np.linalg.eigvalsh(M.ssh(8,0,1)),np.sort(np.r_[np.full(7,-1),0,0,np.full(7,1)]))
    gamma=np.diag(np.tile([1,-1],8));h=M.ssh(8,.5,1);close(gamma@h+h@gamma,0)
    splitting=[float(np.sort(abs(np.linalg.eigvalsh(M.ssh(n,.6,1))))[0]) for n in (8,12,16)]
    assert splitting[2]<splitting[1]<splitting[0]
    return {'minimum_abs_energies_L8_L12_L16':splitting}
