"""Blocking, jackknife errors and saved-record autocorrelation."""
import numpy as np

def blocked_estimate(chains,fn,block=20):
    chains=np.asarray(chains);all_samples=chains.reshape(-1,chains.shape[-1]);estimate=fn(all_samples)
    blocks=chains.reshape(-1,block,chains.shape[-1]);total=len(all_samples)
    leave=[]
    for i in range(len(blocks)):
        leave.append(fn(np.concatenate([blocks[:i].reshape(-1,chains.shape[-1]),blocks[i+1:].reshape(-1,chains.shape[-1])],axis=0)))
    leave=np.array(leave)
    jackknife=np.sqrt((len(leave)-1)*np.mean((leave-leave.mean())**2))
    run_values=np.array([fn(chain) for chain in chains]);between=np.std(run_values,ddof=1)/np.sqrt(len(chains)) if len(chains)>1 else 0.
    return float(estimate),float(max(jackknife,between))


def tau_int(values,max_lag=100,window_fraction=.25,variance_floor=1e-14):
    x=values-values.mean();variance=np.dot(x,x)/len(x)
    if variance<variance_floor:return .5
    tau=.5
    for lag in range(1,min(max_lag,int(len(x)*window_fraction))):
        rho=np.dot(x[:-lag],x[lag:])/((len(x)-lag)*variance)
        if rho<=0:break
        tau+=rho
    return float(tau)
