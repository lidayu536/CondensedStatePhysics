"""Model conventions and Hamiltonian for ising_1d."""
import numpy as np


def transfer_matrix(T,J=1.,h=0.):
    spins=np.array([1.,-1.])
    return np.exp((J*np.outer(spins,spins)+h*(spins[:,None]+spins[None,:])/2)/T)


def thermodynamics(temperatures,J,h):
    """Infinite-chain u, C/kB, m and correlation eigenvalue ratio, kB=1."""
    spins=np.array([1.,-1.]);K=J*np.outer(spins,spins)+h*(spins[:,None]+spins[None,:])/2
    energies=[];heats=[];magnetizations=[];ratios=[]
    for T in temperatures:
        if h==0:
            decay=np.exp(-2*J/T)
            energies.append(-J*np.tanh(J/T));heats.append(4*(J/T)**2*decay/(1+decay)**2)
            magnetizations.append(0.);ratios.append(np.tanh(J/T));continue
        V=np.exp((K-K.max())/T);values,vectors=np.linalg.eigh(V)
        lam=values[-1];v=vectors[:,-1];other=vectors[:,0];first=K*V;second=K*K*V
        derivative=v@first@v
        second_derivative=v@second@v+2*(other@first@v)**2/(lam-values[0])
        energies.append(-derivative/lam)
        heats.append(max(0.,(second_derivative/lam-(derivative/lam)**2)/T**2))
        magnetizations.append(v@np.diag(spins)@v);ratios.append(values[0]/lam)
    return tuple(np.asarray(x) for x in (energies,heats,magnetizations,ratios))
