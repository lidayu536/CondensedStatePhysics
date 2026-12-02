"""Square Ising lattice, kB=1, configurable bonds, field and initialization."""
import numpy as np


def neighbors(s,periodic):
    if periodic:return np.roll(s,1,0)+np.roll(s,-1,0)+np.roll(s,1,1)+np.roll(s,-1,1)
    result=np.zeros_like(s)
    result[1:]+=s[:-1];result[:-1]+=s[1:];result[:,1:]+=s[:,:-1];result[:,:-1]+=s[:,1:]
    return result


def ising_energy(s,J=1.,h=0.,periodic=True):
    if periodic:bonds=np.sum(s*(np.roll(s,1,axis=0)+np.roll(s,1,axis=1)))
    else:bonds=np.sum(s[1:]*s[:-1])+np.sum(s[:,1:]*s[:,:-1])
    return -J*float(bonds)-h*float(s.sum())


def ising_metropolis(L,T,seed,burn=800,sweeps=1600,thin=4,J=1.,h=0.,periodic=True,initial="random"):
    if periodic and L%2:raise ValueError('Periodic checkerboard updates require even L.')
    rng=np.random.default_rng(seed)
    if initial=="random":s=rng.choice([-1,1],size=(L,L)).astype(np.int8)
    elif initial in ("up","down"):s=np.full((L,L),1 if initial=="up" else -1,dtype=np.int8)
    else:raise ValueError("initial must be random, up or down")
    y,x=np.indices((L,L));masks=[(x+y)%2==c for c in (0,1)];records=[]
    for sweep in range(burn+sweeps):
        for mask in masks:
            delta=2*s*(float(J)*neighbors(s,periodic)+float(h))
            accepted=mask&(rng.random((L,L))<np.exp(-np.maximum(delta,0)/T))
            s[accepted]*=-1
        if sweep>=burn and (sweep-burn)%thin==0:
            records.append((ising_energy(s,J,h,periodic)/(L*L),float(s.mean())))
    return np.array(records),s
