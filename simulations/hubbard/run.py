"""Run and plot hubbard; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'hubbard_ed',
 'title': 'Hubbard：二聚体与六点链的电荷代价',
 'chapter': '30-hubbard-chain',
 'method': '固定 Nup、Ndown 的费米 Fock 基底精确对角化；二聚体解析式交叉验证。',
 'parameters': 't=1；二聚体开边界、N=2；六点环 N=5,6,7；U=0,1,2,4,6,8,12。',
 'reading': '左图比较二聚体精确自旋隙和强耦合 4t²/U；右图比较有限六点链的加减粒子代价与双占据。',
 'limits': '六点环在 U=0 就有壳层间隔；有限 Δc 不是直接证明无限链 Mott 隙，也不能用二聚体替代整条链。',
 'order': 7}

def run(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[]
    us=np.linspace(0,12,100);gap=(np.sqrt(us*us+16)-us)/2
    ax[0].plot(us,gap,label='Exact dimer triplet gap');positive=us[us>=1];ax[0].plot(positive,4/positive,'--',label='Strong-coupling 4t^2/U');ax[0].set(xlabel='U / t',ylabel='Spin gap / t',title='Dimer spin gap',ylim=(0,2.6));ax[0].legend()
    gaps=[];doubles=[];scan=[0,1,2,4,6,8,12]
    for U in scan:
        h,basis=M.hubbard(6,U,3,3);e,v=low_eigensystem(h,1)
        prob=abs(v[:,0])**2;D=np.dot(prob,[((s&63)&(s>>6)).bit_count()/6 for s in basis])
        ep=low_eigensystem(M.hubbard(6,U,4,3)[0],1)[0][0];em=low_eigensystem(M.hubbard(6,U,3,2)[0],1)[0][0]
        charge=ep+em-2*e[0];gaps.append(charge);doubles.append(D);rows.append([U,e[0]/6,charge,D])
    ax[1].plot(scan,gaps,'o-',label='Finite-ring charge cost');ax[1].set(xlabel='U / t',ylabel='Charge cost / t',title='Six-site charge and double occupancy')
    right=ax[1].twinx();right.plot(scan,doubles,'s--',color=COLORS[1],label='Double occupancy');right.set_ylabel('Double occupancy per site',color=COLORS[1]);right.grid(False)
    ax[1].legend(loc='upper left',fontsize=9);right.legend(loc='lower right',fontsize=9)
    out.data('hubbard_dimer_exact_exchange',['U','exact_spin_gap','strong_coupling_gap'],[[u,g,4/u if u>0 else ''] for u,g in zip(us,gap)])
    out.data('hubbard_six_site_charge_cost',['U','E0_per_site','finite_charge_cost','double_occupancy_per_site'],rows)
    out.figure('hubbard_dimer_exchange_chain_charge_cost',fig)
