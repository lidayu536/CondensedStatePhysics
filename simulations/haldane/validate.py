"""Independent analytic, symmetry or finite-size checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    values=[M.haldane_chern(0,39,phi=np.pi/2),M.haldane_chern(0,39,phi=-np.pi/2),M.haldane_chern(1,39)]
    close(values,[-1,1,0])
    for mass in (-1.,0.,1.):
        close(M.haldane_chern(mass,39),M.haldane_chern(mass,63))
    crit=3*np.sqrt(3)*.15
    try:M.haldane_chern(crit)
    except ValueError:pass
    else:raise AssertionError('Gap-closing Chern number must be undefined')
    return {'haldane_chern_values':values}
