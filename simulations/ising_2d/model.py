"""Model conventions and Hamiltonian for ising_2d."""
import numpy as np


def ising_energy(s):
    return -float(np.sum(s*(np.roll(s,1,axis=0)+np.roll(s,1,axis=1))))


def ising_metropolis(L,T,seed,burn=800,sweeps=1600,thin=4):
    if L%2:raise ValueError('Periodic checkerboard updates require even L.')
    rng=np.random.default_rng(seed);s=rng.choice([-1,1],size=(L,L)).astype(np.int8)
    y,x=np.indices((L,L));masks=[(x+y)%2==c for c in (0,1)];records=[]
    for sweep in range(burn+sweeps):
        for mask in masks:
            neighbors=np.roll(s,1,0)+np.roll(s,-1,0)+np.roll(s,1,1)+np.roll(s,-1,1)
            delta=2*s*neighbors
            accepted=mask&(rng.random((L,L))<np.exp(-np.maximum(delta,0)/T))
            s[accepted]*=-1
        if sweep>=burn and (sweep-burn)%thin==0:
            records.append((ising_energy(s)/(L*L),float(s.mean())))
    return np.array(records),s
