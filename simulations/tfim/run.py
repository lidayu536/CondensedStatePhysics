"""Run and plot tfim; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'tfim_ed',
 'title': '横场 Ising：有限链能隙与量子涨落',
 'chapter': '26-transverse-ising',
 'method': '低能精确对角化；适用的周期偶数链与有限 JW 能量比较。',
 'reading': '左图区分最低双态劈裂与更高激发；右图展示横向场极化。虚线 g=1 是无限链临界参考，不是有限链奇点。',
 'limits': '有序侧 E1−E0 可来自对称态双重态劈裂，不能当作体准粒子能隙；有限 L 只展示前兆。',
 'order': 1}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J","check_tolerance");sizes(p["sizes"],minimum=3 if p["periodic"] else 2);solver(p["solver"])
    bounded(p["levels"],3,2**min(p["sizes"]),"levels")
    if min(grid(p["g"]))<0:raise ValueError("This JW comparison uses nonnegative g")
    if p["higher_gap_size"] is not None and p["higher_gap_size"] not in p["sizes"]:raise ValueError("higher_gap_size must be in sizes")


from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J","check_tolerance");sizes(p["sizes"],minimum=3);solver(p["solver"])
    if min(grid(p["g"]))<0:raise ValueError("This JW comparison uses nonnegative g")
    if p["higher_gap_size"] is not None and p["higher_gap_size"] not in p["sizes"]:raise ValueError("higher_gap_size must be in sizes")


def run(out,p):
    from simulations.common.numerics import low_eigensystem
    J=p["J"];gvalues=grid(p["g"])
    if p["include_critical"] and min(gvalues)<=1<=max(gvalues):gvalues=np.unique(np.r_[gvalues,1.])
    rows=[];allgaps=[];fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    higher=p["higher_gap_size"] if p["higher_gap_size"] is not None else max(p["sizes"])
    for L in p["sizes"]:
        first=[];second=[];mag=[];states=np.arange(1<<L)
        for g in gvalues:
            e,v=low_eigensystem(M.tfim(L,g,J=J,periodic=p["periodic"]),p["levels"],**p["solver"]);psi=v[:,0]
            mx=sum(np.vdot(psi,psi[states^(1<<j)]).real for j in range(L))/L
            gaps=np.maximum(e[1:]-e[0],0);first.append(gaps[0]);second.append(gaps[1]);mag.append(mx);allgaps.append(gaps[0])
            error=''
            if p["periodic"] and L%2==0:
                k=(2*np.arange(L)+1)*np.pi/L;jw=-J*np.sqrt(1+g*g-2*g*np.cos(k)).sum()
                error=e[0]-jw
                if abs(error)>p["check_tolerance"]:raise ValueError("Finite JW cross-check failed")
            rows.append([L,g,e[0]/L,*gaps[:2],mx,error,*gaps[2:]])
        line=ax[0].plot(gvalues,np.array(first)/J,label=f'L={L}, E1-E0')[0]
        if L==higher:ax[0].plot(gvalues,np.array(second)/J,'--',color=line.get_color(),label=f'L={L}, E2-E0')
        ax[1].plot(gvalues,mag,label=f'L={L}')
    if min(gvalues)<=1<=max(gvalues):
        for a in ax:a.axvline(1,color='#66717f',ls=':')
    ax[0].set(xlabel='g = h/J',ylabel='Finite-size gap / J',title='Finite-size energy gaps');ax[0].legend(fontsize=9)
    ax[1].set(xlabel='g = h/J',ylabel=r'$\langle\sigma^x\rangle$',title='Transverse polarization');ax[1].legend()
    out.data('transverse_ising_finite_size',['L','g','E0_per_site','E1_minus_E0','E2_minus_E0','magnetization_x','ED_minus_JW_energy',*[f'E{i}_minus_E0' for i in range(3,p["levels"])]],rows)
    out.figure('transverse_ising_gaps_polarization',fig)
    return dict(min_finite_gap=float(min(allgaps)),max_transverse_magnetization=float(max(r[5] for r in rows)))
