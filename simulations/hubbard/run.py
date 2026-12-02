"""Run and plot hubbard; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'hubbard_ed',
 'title': 'Hubbard：二聚体与六点链的电荷代价',
 'chapter': '30-hubbard-chain',
 'method': '指定粒子数 Fock 扇区的精确对角化；二聚体解析比较。',
 'reading': '左图比较二聚体精确自旋隙和强耦合 4t²/U；右图比较有限六点链的加减粒子代价与双占据。',
 'limits': '六点环在 U=0 就有壳层间隔；有限 Δc 不是直接证明无限链 Mott 隙，也不能用二聚体替代整条链。',
 'order': 7}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t","strong_coupling_min_ratio");sizes([p["L"]],minimum=3 if p["periodic"] else 2);solver(p["solver"])
    for key in ("nup","ndown"):bounded(p[key],0,p["L"],key)
    for key in ("add_spin","remove_spin"):
        if p[key] not in ("up","down"):raise ValueError(key+" must be up or down")
    if p["nup" if p["add_spin"]=="up" else "ndown"]==p["L"]:raise ValueError("Addition sector is full")
    if p["nup" if p["remove_spin"]=="up" else "ndown"]==0:raise ValueError("Removal sector is empty")
    if min(grid(p["dimer_U"]))<0:raise ValueError("Dimer comparison uses repulsive U")


def run(out,p):
    from simulations.common.numerics import low_eigensystem
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];t=p["t"];L=p["L"]
    us=grid(p["dimer_U"]);gap=(np.sqrt(us*us+16*t*t)-us)/2
    ax[0].plot(us/t,gap/t,label='Exact dimer triplet gap');positive=us[us/t>=p["strong_coupling_min_ratio"]]
    ax[0].plot(positive/t,4*t/positive,'--',label='Strong-coupling 4t^2/U')
    ax[0].set(xlabel='U / t',ylabel='Spin gap / t',title='Dimer spin gap');ax[0].legend()
    gaps=[];doubles=[];mask=(1<<L)-1;pop=[p["nup"],p["ndown"]]
    add=pop.copy();add[0 if p["add_spin"]=="up" else 1]+=1
    remove=pop.copy();remove[0 if p["remove_spin"]=="up" else 1]-=1
    for U in p["U"]:
        h,basis=M.hubbard(L,U,*pop,t=t,periodic=p["periodic"]);e,v=low_eigensystem(h,1,**p["solver"])
        prob=abs(v[:,0])**2;D=np.dot(prob,[((s&mask)&(s>>L)).bit_count()/L for s in basis])
        ep=low_eigensystem(M.hubbard(L,U,*add,t=t,periodic=p["periodic"])[0],1,**p["solver"])[0][0]
        em=low_eigensystem(M.hubbard(L,U,*remove,t=t,periodic=p["periodic"])[0],1,**p["solver"])[0][0]
        charge=ep+em-2*e[0];gaps.append(charge);doubles.append(D);rows.append([U,e[0]/L,charge,D])
    ax[1].plot(np.array(p["U"])/t,np.array(gaps)/t,'o-',label='Selected-sector charge cost')
    ax[1].set(xlabel='U / t',ylabel='Charge cost / t',title=f'L={L} charge and double occupancy')
    right=ax[1].twinx();right.plot(np.array(p["U"])/t,doubles,'s--',color=COLORS[1],label='Double occupancy');right.set_ylabel('Double occupancy per site',color=COLORS[1]);right.grid(False)
    ax[1].legend(loc='upper left',fontsize=9);right.legend(loc='lower right',fontsize=9)
    out.data('hubbard_dimer_exact_exchange',['U','exact_spin_gap','strong_coupling_gap'],[[u,g,4*t*t/u if u>0 else ''] for u,g in zip(us,gap)])
    out.data('hubbard_chain_charge_cost',['U','E0_per_site','finite_charge_cost','double_occupancy_per_site'],rows)
    out.figure('hubbard_dimer_exchange_chain_charge_cost',fig)
    return dict(min_charge_cost=float(min(gaps)),max_double_occupancy=float(max(doubles)))
