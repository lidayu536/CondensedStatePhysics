"""Independent analytic, symmetry or finite-size checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    bdg=np.linalg.eigvalsh(M.xy_bdg(4,.7,h=.3));positive=bdg[4:]
    manybody=[-.5*positive.sum()+sum(positive[j] for j in range(4) if (s>>j)&1) for s in range(16)]
    err=close(np.sort(manybody),np.linalg.eigvalsh(M.xy_spin(4,.7,h=.3).toarray()))
    return {'XY_full_spectrum_spin_BdG_error':err}
