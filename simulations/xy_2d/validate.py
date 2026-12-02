"""Independent analytic, symmetry or finite-size checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    x=np.arange(-24,25);xx,yy=np.meshgrid(x,x)
    theta=np.arctan2(yy-.5,xx+8.5)-np.arctan2(yy-.5,xx-8.5)
    charge=M.vorticity(theta)
    assert sorted(np.round(charge[abs(charge)>.5]).astype(int).tolist())==[-1,1]
    sizes=np.array([48,64,96,128]);energies=[]
    for L in sizes:
        a=np.arange(L)-(L-1)/2;X,Y=np.meshgrid(a,a);energies.append(M.xy_energy(np.arctan2(Y,X)))
    slope=np.polyfit(np.log(sizes),energies,1)[0]
    assert abs(slope-np.pi)<.04
    return {'single_vortex_log_slope':float(slope)}
