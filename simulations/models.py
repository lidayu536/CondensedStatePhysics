"""Model definitions. Energies use J=t=k_B=1 unless specified.

Spin operators in XXZ are S=sigma/2. TFIM uses Pauli matrices instead.
Fermion orbital order: all up sites, then all down sites.
Berry convention: A=i<u|grad u>; counterclockwise (kx,ky) orientation.
"""
from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix

SX=np.array([[0,1],[1,0]],dtype=complex)
SY=np.array([[0,-1j],[1j,0]],dtype=complex)
SZ=np.diag([1.,-1.]).astype(complex)

def bonds(L,periodic):
    return [(j,j+1) for j in range(L-1)]+([(L-1,0)] if periodic else [])

def transfer_matrix(T,J=1.,h=0.):
    spins=np.array([1.,-1.])
    return np.exp((J*np.outer(spins,spins)+h*(spins[:,None]+spins[None,:])/2)/T)

def tfim(L,g,J=1.,periodic=True):
    states=np.arange(1<<L,dtype=np.int64)
    spin=np.array([1-2*((states>>j)&1) for j in range(L)])
    diagonal=sum(-J*spin[i]*spin[j] for i,j in bonds(L,periodic))
    rows=[states];cols=[states];vals=[diagonal]
    for j in range(L):
        rows.append(states);cols.append(states^(1<<j));vals.append(np.full(len(states),-J*g))
    H=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(len(states),len(states))).tocsr()
    return H

def bit_basis(L,N):
    return [sum(1<<j for j in indices) for indices in combinations(range(L),N)]

def xxz(L,delta,nup=None,periodic=True,J=1.):
    basis=bit_basis(L,L//2 if nup is None else nup)
    index={s:i for i,s in enumerate(basis)}
    rows=[];cols=[];vals=[]
    for col,s in enumerate(basis):
        diagonal=0.
        for i,j in bonds(L,periodic):
            zi=.5-((s>>i)&1);zj=.5-((s>>j)&1)
            diagonal+=J*delta*zi*zj
            if ((s>>i)&1)!=((s>>j)&1):
                rows.append(index[s^(1<<i)^(1<<j)]);cols.append(col);vals.append(J/2)
        rows.append(col);cols.append(col);vals.append(diagonal)
    return coo_matrix((vals,(rows,cols)),shape=(len(basis),len(basis))).tocsr(),basis

def xy_spin(L,gamma,h=.3,J=1.):
    """Open anisotropic XY chain, S=sigma/2, full spin basis."""
    basis=np.arange(1<<L);rows=[];cols=[];values=[]
    for col,s in enumerate(basis):
        zsum=sum(.5-((int(s)>>j)&1) for j in range(L))
        rows.append(col);cols.append(col);values.append(-h*zsum)
        for j in range(L-1):
            same=((int(s)>>j)&1)==((int(s)>>(j+1))&1)
            rows.append(int(s)^(1<<j)^(1<<(j+1)));cols.append(col);values.append(J*gamma/2 if same else J/2)
    return coo_matrix((values,(rows,cols)),shape=(len(basis),len(basis))).tocsr()

def ssh(cells,t1,t2,staggered=0.):
    H=np.diag(np.tile([staggered,-staggered],cells))
    for j in range(2*cells-1):
        H[j,j+1]=H[j+1,j]=-(t1 if j%2==0 else t2)
    return H

def kitaev(L,mu,t=1.,delta=.7):
    h=np.diag(np.full(L,-mu))
    pairing=np.zeros((L,L))
    for j in range(L-1):
        h[j,j+1]=h[j+1,j]=-t
        pairing[j,j+1]=delta;pairing[j+1,j]=-delta
    # Nambu order (c_0,...,c_{L-1},c_0^dagger,...,c_{L-1}^dagger).
    return np.block([[h,pairing],[-pairing,-h.T]])

def hop(state,source,target):
    if not (state>>source)&1 or (state>>target)&1:return None
    sign=(-1)**((state&((1<<source)-1)).bit_count())
    intermediate=state^(1<<source)
    sign*=(-1)**((intermediate&((1<<target)-1)).bit_count())
    return intermediate|(1<<target),sign

def hubbard(L,U,nup,ndown,t=1.,periodic=True):
    basis=[up|(down<<L) for up in bit_basis(L,nup) for down in bit_basis(L,ndown)]
    index={s:i for i,s in enumerate(basis)}
    rows=[];cols=[];vals=[];mask=(1<<L)-1
    for col,s in enumerate(basis):
        rows.append(col);cols.append(col);vals.append(U*((s&mask)&(s>>L)).bit_count())
        for i,j in bonds(L,periodic):
            for offset in (0,L):
                for source,target in ((i+offset,j+offset),(j+offset,i+offset)):
                    result=hop(s,source,target)
                    if result is not None:
                        new,sign=result;rows.append(index[new]);cols.append(col);vals.append(-t*sign)
    return coo_matrix((vals,(rows,cols)),shape=(len(basis),len(basis))).tocsr(),basis

def square_band(kx,ky,t=1.,tp=0.):
    return -2*t*(np.cos(kx)+np.cos(ky))-4*tp*np.cos(kx)*np.cos(ky)

DELTA=np.array([[0.,-1.],[np.sqrt(3)/2,.5],[-np.sqrt(3)/2,.5]])
A1=DELTA[1]-DELTA[0];A2=DELTA[2]-DELTA[0]
B=2*np.pi*np.linalg.inv(np.array([A1,A2])).T
KPOINT=np.array([4*np.pi/(3*np.sqrt(3)),0.])
MPOINT=(B[0]+B[1])/2
NNN=np.array([DELTA[1]-DELTA[2],DELTA[2]-DELTA[0],DELTA[0]-DELTA[1]])

def graphene_f(k,periodic_gauge=False):
    vectors=np.array([[0.,0.],A1,A2]) if periodic_gauge else DELTA
    return np.exp(1j*np.einsum('...d,vd->...v',k,vectors)).sum(axis=-1)

def haldane_d(k,M=0.,t2=.15,phi=np.pi/2):
    f=graphene_f(k,periodic_gauge=True)
    mass=M-2*t2*np.sin(phi)*np.sin(np.einsum('...d,vd->...v',k,NNN)).sum(axis=-1)
    return np.stack([-f.real,f.imag,mass],axis=-1)

def qwz_d(kx,ky,m):
    return np.stack(np.broadcast_arrays(np.sin(kx),np.sin(ky),m+np.cos(kx)+np.cos(ky)),axis=-1)

def two_band(d):
    return d[...,0,None,None]*SX+d[...,1,None,None]*SY+d[...,2,None,None]*SZ

def lower_states(d):
    return np.linalg.eigh(two_band(d))[1][...,0]

def chern_states(u):
    linkx=np.sum(u.conj()*np.roll(u,-1,axis=0),axis=-1)
    linky=np.sum(u.conj()*np.roll(u,-1,axis=1),axis=-1)
    if min(np.min(np.abs(linkx)),np.min(np.abs(linky)))<1e-10:
        raise ValueError('Vanishing overlap: refine mesh or check the gap.')
    ux=linkx/np.abs(linkx);uy=linky/np.abs(linky)
    product=ux*np.roll(uy,-1,axis=0)*np.roll(ux,-1,axis=1).conj()*uy.conj()
    # Overlap links carry -A for the A=i<u|grad u> convention.
    flux=-np.angle(product)
    return float(flux.sum()/(2*np.pi)),flux

def qwz_chern(m,N=41):
    if min(abs(m-c) for c in (-2,0,2))<1e-9:raise ValueError('Chern number undefined at a closing gap.')
    k=np.linspace(-np.pi,np.pi,N,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij')
    d=qwz_d(kx,ky,m)
    return chern_states(lower_states(d))[0]

def haldane_chern(M,N=39,t2=.15,phi=np.pi/2):
    masses=[M+3*np.sqrt(3)*t2*np.sin(phi),M-3*np.sqrt(3)*t2*np.sin(phi)]
    if min(abs(v) for v in masses)<1e-9:raise ValueError('Chern number undefined at a closing gap.')
    u=np.arange(N)/N;uv=np.stack(np.meshgrid(u,u,indexing='ij'),axis=-1)
    k=uv[...,0,None]*B[0]+uv[...,1,None]*B[1]
    return chern_states(lower_states(haldane_d(k,M,t2,phi)))[0]

def qwz_strip(kx,m,width=24):
    onsite=np.sin(kx)*SX+(m+np.cos(kx))*SZ
    forward=(SZ-1j*SY)/2
    H=np.kron(np.eye(width),onsite)
    for j in range(width-1):
        H[2*j:2*j+2,2*j+2:2*j+4]=forward
        H[2*j+2:2*j+4,2*j:2*j+2]=forward.conj().T
    return H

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

def xy_energy(theta):
    return float(np.sum(1-np.cos(np.diff(theta,axis=0)))+np.sum(1-np.cos(np.diff(theta,axis=1))))

def wrap(angle):return (angle+np.pi)%(2*np.pi)-np.pi

def vorticity(theta):
    dx=wrap(np.diff(theta,axis=1));dy=wrap(np.diff(theta,axis=0))
    return (dx[:-1]+dy[:,1:]-dx[1:]-dy[:,:-1])/(2*np.pi)
