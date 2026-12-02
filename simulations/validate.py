"""Independent analytic, small-system, symmetry and sampling validation."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ.setdefault(key,'1')
from pathlib import Path
import sys,json,csv
import numpy as np
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from simulations import models as M
from scipy.sparse.linalg import eigsh

RECORDS=[]
def check(name,fn):
    detail=fn() or {}
    RECORDS.append({'name':name,'passed':True,'metrics':detail});print('PASS:',name,flush=True)
def close(a,b,tol=1e-10):
    error=float(np.max(abs(np.asarray(a)-np.asarray(b))))
    assert error<tol,(error,a,b)
    return error
def ground(h):return float(np.linalg.eigvalsh(h.toarray() if hasattr(h,'toarray') else h)[0])

def transfer_check():
    L=8;T=1.7;h=.23;states=np.arange(1<<L);spins=1-2*((states[:,None]>>np.arange(L))&1)
    energy=-np.sum(spins*np.roll(spins,-1,axis=1),axis=1)-h*spins.sum(axis=1)
    direct=np.exp(-energy/T).sum();matrix=np.trace(np.linalg.matrix_power(M.transfer_matrix(T,h=h),L))
    return {'partition_relative_error':close(matrix/direct,1)}

def tfim_check():
    L=4;g=.7
    def local(op,j):
        result=np.array([[1.]])
        for k in range(L):result=np.kron(result,op if k==j else np.eye(2))
        return result
    exact=np.zeros((1<<L,1<<L),complex)
    for j in range(L):exact-=local(M.SZ,j)@local(M.SZ,(j+1)%L)+g*local(M.SX,j)
    bit=M.tfim(L,g).toarray();close(bit,exact)
    close(ground(M.tfim(6,0)),-6)
    k=(2*np.arange(6)+1)*np.pi/6;known=-np.sqrt(2-2*np.cos(k)).sum();err=close(ground(M.tfim(6,1)),known)
    return {'Pauli_kronecker_matrix_error':close(bit,exact),'critical_finite_energy_error':err}

def xxz_check():
    # A single open bond, including the Sz=+-1 triplets.
    eigen=[]
    for n in range(3):eigen.extend(np.linalg.eigvalsh(M.xxz(2,1,nup=n,periodic=False)[0].toarray()))
    close(sorted(eigen),[-.75,.25,.25,.25])
    L=8;one=np.cos(np.arange(1,L+1)*np.pi/(L+1));expected=np.sort(one)[:L//2].sum()
    err=close(ground(M.xxz(L,0,periodic=False)[0]),expected)
    # Entire L=4 XY many-body spectrum, reconstructed from BdG occupations.
    bdg=np.linalg.eigvalsh(M.kitaev(4,.3,t=-.5,delta=.7/2));positive=bdg[4:]
    manybody=[-.5*positive.sum()+sum(positive[j] for j in range(4) if (s>>j)&1) for s in range(16)]
    xyerr=close(np.sort(manybody),np.linalg.eigvalsh(M.xy_spin(4,.7,h=.3).toarray()))
    return {'open_XX_free_fermion_energy_error':err,'XY_full_spectrum_spin_BdG_error':xyerr}

def ssh_check():
    close(np.linalg.eigvalsh(M.ssh(8,0,1)),np.sort(np.r_[np.full(7,-1),0,0,np.full(7,1)]))
    gamma=np.diag(np.tile([1,-1],8));h=M.ssh(8,.5,1);close(gamma@h+h@gamma,0)
    splitting=[float(np.sort(abs(np.linalg.eigvalsh(M.ssh(n,.6,1))))[0]) for n in (8,12,16)]
    assert splitting[2]<splitting[1]<splitting[0]
    return {'minimum_abs_energies_L8_L12_L16':splitting}

def kitaev_check():
    L=12;h=M.kitaev(L,.4);swap=np.block([[np.zeros((L,L)),np.eye(L)],[np.eye(L),np.zeros((L,L))]])
    herm=close(h,h.conj().T);ph=close(swap@h.conj()@swap,-h);e=np.linalg.eigvalsh(h);close(e,-e[::-1])
    exact=np.linalg.eigvalsh(M.kitaev(L,0,delta=1));close(np.sort(abs(exact)),np.r_[0,0,np.full(2*L-2,2)])
    return {'hermiticity_error':herm,'particle_hole_error':ph}

def hubbard_check():
    errors=[]
    for u in (0,2,8):
        h,b=M.hubbard(2,u,1,1,periodic=False);close(h.toarray(),h.toarray().T)
        errors.append(close(ground(h),(u-np.sqrt(u*u+16))/2))
    close(ground(M.hubbard(6,0,3,3)[0]),-8)
    eplus=ground(M.hubbard(6,0,4,3)[0]);eminus=ground(M.hubbard(6,0,3,2)[0]);close(eplus+eminus+16,2)
    return {'max_dimer_energy_error':max(errors),'free_ring_charge_cost':eplus+eminus+16}

def geometry_check():
    close(abs(M.graphene_f(np.zeros(2))),3);close(abs(M.graphene_f(M.KPOINT)),0);close(abs(M.graphene_f(M.MPOINT)),1)
    q=1e-6;slope=abs(M.graphene_f(M.KPOINT+np.array([q,0])))/q;close(slope,1.5,1e-5)
    rng=np.random.default_rng(13);k=rng.normal(size=(10,2));close(abs(M.graphene_f(k)),abs(M.graphene_f(k,True)))
    close(M.graphene_f(k,True),M.graphene_f(k+M.B[0],True))
    close(M.square_band(0,0),-4);close(M.square_band(np.pi,np.pi),4);close(M.square_band(np.pi,0),0)
    return {'Dirac_cut_slope':float(slope)}

def topology_check():
    values=[M.qwz_chern(m,41) for m in (-3,-1,1,3)];close(values,[0,1,-1,0])
    k=np.linspace(-np.pi,np.pi,101,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');d=M.qwz_d(kx,ky,-1);u=M.lower_states(d)
    rng=np.random.default_rng(17);phase=np.exp(1j*rng.uniform(-np.pi,np.pi,size=u.shape[:-1]));c0=M.chern_states(u)[0];c1=M.chern_states(u*phase[...,None])[0];close(c0,c1)
    dx=np.stack([np.cos(kx),np.zeros_like(kx),-np.sin(kx)],axis=-1);dy=np.stack([np.zeros_like(ky),np.cos(ky),-np.sin(ky)],axis=-1)
    curvature=np.sum(d*np.cross(dx,dy),axis=-1)/(2*np.linalg.norm(d,axis=-1)**3);integral=curvature.mean()*2*np.pi;close(integral,1,1e-6)
    haldane=[M.haldane_chern(0,39,phi=np.pi/2),M.haldane_chern(0,39,phi=-np.pi/2),M.haldane_chern(1,39)];close(haldane,[-1,1,0])
    rejected=0
    for mass in (-2,0,2):
        try:M.qwz_chern(mass)
        except ValueError:rejected+=1
    assert rejected==3
    return {'qwz_chern_values':values,'haldane_chern_values':haldane,'random_gauge_error':float(abs(c0-c1)),'curvature_integral':float(integral)}

def monte_carlo_check():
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

def output_check():
    catalog=json.loads((ROOT/'simulations/catalog.json').read_text(encoding='utf-8'))
    assert len(catalog['cases'])==13
    figures=[];tables=[]
    for case in catalog['cases']:
        assert case['limits'] and case['parameters'] and case['command']
        for filename in case['figures']:
            p=ROOT/filename;assert p.exists() and p.stat().st_size>1000
            figures.append(filename)
        for filename in case['data']:
            with (ROOT/filename).open(encoding='utf-8') as f:
                rows=list(csv.reader(f));assert len(rows)>1
                for row in rows[1:]:
                    assert len(row)==len(rows[0])
                    for value in row:
                        if value:assert np.isfinite(float(value)),(filename,value)
            tables.append(filename)
    # Validate generated topological scan integers and the vortex energy slope.
    vortex=next(c for c in catalog['cases'] if c['key']=='xy_vortices')
    energyfile=next(x for x in vortex['data'] if 'energy_size' in x)
    data=np.genfromtxt(ROOT/energyfile,delimiter=',',names=True);slope=np.polyfit(data['log_L'][-4:],data['excess_energy'][-4:],1)[0]
    assert abs(slope-np.pi)<.04
    return {'cases':len(catalog['cases']),'figures_png_svg':len(figures),'data_tables':len(tables),'single_vortex_log_slope':float(slope)}

def main():
    for name,fn in [('transfer matrix versus full enumeration',transfer_check),('TFIM Pauli construction and finite JW energy',tfim_check),('spin normalization and XX free-fermion limit',xxz_check),('SSH symmetry, exact limit and length dependence',ssh_check),('BdG Hermiticity, particle-hole and exact Majorana point',kitaev_check),('Hubbard dimer and free finite ring',hubbard_check),('square and honeycomb geometry limits',geometry_check),('Chern sign, gauge, mesh and analytic curvature',topology_check),('Metropolis versus exact 4x4 enumeration',monte_carlo_check),('exported figures, raw data and vortex scaling',output_check)]:check(name,fn)
    result={'reference_date':'2026-12-02','passed':True,'checks':RECORDS}
    (ROOT/'simulations/validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'{len(RECORDS)} scientific validation groups passed.')

if __name__=='__main__':main()
