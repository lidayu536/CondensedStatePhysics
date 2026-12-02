"""Independent analytic and small-system checks."""
import numpy as np
from . import model as M
from simulations.common.validation import close, ground

def validate():
    L=4;T=2.5;states=np.arange(1<<(L*L),dtype=np.int64);s=(1-2*((states[:,None]>>np.arange(L*L))&1)).reshape(-1,L,L)
    energy=-np.sum(s*(np.roll(s,1,axis=1)+np.roll(s,1,axis=2)),axis=(1,2));weight=np.exp(-(energy-energy.min())/T);weight/=weight.sum()
    exacte=np.dot(weight,energy)/(L*L);exactm=np.dot(weight,abs(s.mean(axis=(1,2))))
    samples,final=M.ising_metropolis(L,T,seed=137,burn=1000,sweeps=12000,thin=2)
    meane=samples[:,0].mean();meanm=abs(samples[:,1]).mean()
    assert abs(meane-exacte)<.035,(meane,exacte)
    assert abs(meanm-exactm)<.025,(meanm,exactm)
    rng=np.random.default_rng(19);test=rng.choice([-1,1],size=(8,8));old=M.ising_energy(test);j,k=3,5
    expected=2*test[j,k]*(test[j-1,k]+test[j+1,k]+test[j,k-1]+test[j,k+1]);test[j,k]*=-1;close(M.ising_energy(test)-old,expected)
    return {'exact_4x4_energy':float(exacte),'sampled_4x4_energy':float(meane),'exact_abs_m':float(exactm),'sampled_abs_m':float(meanm),'saved_records':len(samples)}
