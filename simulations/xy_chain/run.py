"""Run and plot xy_chain; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M
from simulations.common.operators import SZ, SY

CASE = {'key': 'xy_chain',
 'title': 'XY 链：自旋矩阵与自由配对映射',
 'chapter': '27-spin-chains',
 'method': '完整自旋基底与开放链 BdG 分别对角化，交叉核对基态能量。',
 'parameters': 'S=σ/2、J=1；开放 L=8,24；h=0.3、γ=0…1。',
 'reading': '左图比较 XX 极限与 XY 配对各向异性的准粒子色散；右图实线为 BdG 基态能量，圆点为独立八点自旋对角化。',
 'limits': 'XY 不守恒总 Sz，不能使用 XXZ 的固定磁化扇区；图中的 γ 是平面各向异性，区别于 XXZ 的 Δ。',
 'order': 3}

def run(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');bands=[];ground=[]
    k=np.linspace(-np.pi,np.pi,401);field=.3
    for gamma in (0.,.5,1.):
        hblocks=(np.cos(k)-field)[:,None,None]*SZ+(gamma*np.sin(k))[:,None,None]*SY
        positive=np.linalg.eigvalsh(hblocks)[:,1]
        ax[0].plot(k,positive,label=f'gamma={gamma:g}');bands.extend([[gamma,q,e] for q,e in zip(k,positive)])
    gammas=np.linspace(0,1,21)
    for L in (8,24):
        energies=[]
        for gamma in gammas:
            bdg=np.linalg.eigvalsh(M.xy_bdg(L,gamma,h=field));e0=-bdg[L:].sum()/2;energies.append(e0/L)
            spin=low_eigensystem(M.xy_spin(L,gamma,h=field),1)[0][0] if L==8 else None
            if spin is not None:assert abs(spin-e0)<1e-8
            ground.append([L,gamma,e0/L,spin/L if spin is not None else ''])
        ax[1].plot(gammas,energies,label=f'Open BdG L={L}')
        if L==8:ax[1].plot(gammas,energies,'o',ms=3,label='Independent spin ED L=8')
    ax[0].set(xlabel='Momentum k',ylabel='Positive quasiparticle energy / J',title='XY anisotropy opens a pairing gap');ax[0].legend()
    ax[1].set(xlabel='XY anisotropy gamma',ylabel='E0 / (LJ)',title='Spin ED and fermion BdG agree');ax[1].legend(fontsize=9)
    out.data('xy_anisotropy_quasiparticle_bands',['gamma','k','positive_energy'],bands)
    out.data('xy_spin_bdg_ground_energy',['L','gamma','bdg_E0_per_site','spin_ED_E0_per_site'],ground)
    out.figure('xy_anisotropy_bands_spin_bdg_comparison',fig)
