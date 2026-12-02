"""Run and plot xxz; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'xxz_ed',
 'title': 'XXZ：基态能量与自旋关联',
 'chapter': '27-spin-chains',
 'method': '在总 Sz=0 扇区构造稀疏矩阵并精确对角化。',
 'parameters': 'S=σ/2、J=1；周期 L=8,10；Δ=−0.8…2。',
 'reading': '左图跟随基态能量，右图关联函数的交错符号反映反铁磁关联。',
 'limits': '只求一个磁化扇区，不扫描 Δ<−1 的铁磁基态；有限链的关联不等于无限链的长程序。',
 'order': 2}

def run(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[]
    for L in (8,10):
        ds=np.linspace(-.8,2,29);energies=[]
        for d in ds:
            h,basis=M.xxz(L,d);e,v=low_eigensystem(h,2);energies.append(e[0]/L);rows.append([L,d,e[0]/L,e[1]-e[0]])
        ax[0].plot(ds,energies,label=f'L={L}')
    ax[0].set(xlabel=r'Anisotropy $\Delta$',ylabel='E0 / (LJ)',title='Ground energy (Sz = 0)');ax[0].legend()
    correlations=[];L=10
    for d in (0.,1.,2.):
        h,basis=M.xxz(L,d);e,v=low_eigensystem(h,1);prob=np.abs(v[:,0])**2
        z=np.array([[.5-((s>>j)&1) for s in basis] for j in range(L)])
        corr=np.array([sum(np.dot(prob,z[j]*z[(j+r)%L]) for j in range(L))/L for r in range(L//2+1)])
        ax[1].plot(np.arange(len(corr)),corr,'o-',label=f'Delta={d:g}')
        correlations.extend([[d,r,c] for r,c in enumerate(corr)])
    ax[1].axhline(0,color='#66717f',lw=.8);ax[1].set(xlabel='Separation r (sites)',ylabel=r'$\langle S^z_jS^z_{j+r}\rangle$',title='Finite-chain spin correlations');ax[1].legend()
    out.data('xxz_ground_state_scan',['L','delta','E0_per_site','sector_gap'],rows)
    out.data('xxz_spin_correlations',['delta','distance','correlation_zz'],correlations)
    out.figure('xxz_energy_spin_correlations',fig)
