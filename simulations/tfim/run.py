"""Run and plot tfim; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'tfim_ed',
 'title': '横场 Ising：有限链能隙与量子涨落',
 'chapter': '26-transverse-ising',
 'method': '稀疏精确对角化；与周期链偶宇称自由费米能量比较。',
 'parameters': 'Pauli 约定；J=1；周期 L=6,8,10；h/J=0.2…1.8。',
 'reading': '左图区分最低双态劈裂与更高激发；右图展示横向场极化。虚线 g=1 是无限链临界参考，不是有限链奇点。',
 'limits': '有序侧 E1−E0 可来自对称态双重态劈裂，不能当作体准粒子能隙；有限 L 只展示前兆。',
 'order': 1}

def run(out):
    gvalues=np.unique(np.r_[np.linspace(.2,1.8,33),1.]);rows=[]
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    for L in (6,8,10):
        first=[];second=[];mag=[]
        states=np.arange(1<<L)
        for g in gvalues:
            e,v=low_eigensystem(M.tfim(L,g),3);psi=v[:,0]
            mx=sum(np.vdot(psi,psi[states^(1<<j)]).real for j in range(L))/L
            gaps=np.maximum(e[1:]-e[0],0)
            first.append(gaps[0]);second.append(gaps[1]);mag.append(mx)
            k=(2*np.arange(L)+1)*np.pi/L
            jw=-np.sqrt(1+g*g-2*g*np.cos(k)).sum()
            assert abs(e[0]-jw)<1e-8
            rows.append([L,g,e[0]/L,*gaps,mx,e[0]-jw])
        line=ax[0].plot(gvalues,first,label=f'L={L}, E1-E0')[0]
        if L==10:ax[0].plot(gvalues,second,'--',color=line.get_color(),label='L=10, E2-E0')
        ax[1].plot(gvalues,mag,label=f'L={L}')
    for a in ax:a.axvline(1,color='#66717f',ls=':',label=None)
    ax[0].set(xlabel='g = h/J',ylabel='Finite-size gap / J',title='Finite-size energy gaps');ax[0].legend(fontsize=9)
    ax[1].set(xlabel='g = h/J',ylabel=r'$\langle\sigma^x\rangle$',title='Transverse polarization');ax[1].legend()
    out.data('transverse_ising_finite_size',['L','g','E0_per_site','E1_minus_E0','E2_minus_E0','magnetization_x','ED_minus_JW_energy'],rows)
    out.figure('transverse_ising_gaps_polarization',fig)
