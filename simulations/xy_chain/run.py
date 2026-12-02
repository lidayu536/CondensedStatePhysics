"""Run and plot xy_chain; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M
from simulations.common.operators import SZ, SY

CASE = {'key': 'xy_chain',
 'title': 'XY 链：自旋矩阵与自由配对映射',
 'chapter': '27-spin-chains',
 'method': '开放链 BdG；在配置允许的尺寸内，用完整自旋矩阵独立核对。',
 'reading': '左图比较 XX 极限与 XY 配对各向异性的准粒子色散；右图实线为 BdG 基态能量，圆点为独立小尺寸自旋对角化。',
 'limits': 'XY 不守恒总 Sz，不能使用 XXZ 的固定磁化扇区；图中的 γ 是平面各向异性，区别于 XXZ 的 Δ。',
 'order': 3}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J","check_tolerance");positive(p,"spin_check_max_size",zero=True);sizes(p["sizes"]);solver(p["solver"])
    grid(p["gamma"]);grid(p["k"])


from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J","check_tolerance");positive(p,"spin_check_max_size",zero=True);sizes(p["sizes"]);solver(p["solver"])
    grid(p["gamma"]);grid(p["k"])


def run(out,p):
    from simulations.common.numerics import low_eigensystem
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');bands=[];ground=[]
    k=grid(p["k"]);field=p["h"];J=p["J"]
    for gamma in p["band_gammas"]:
        hblocks=(J*np.cos(k)-field)[:,None,None]*SZ+(J*gamma*np.sin(k))[:,None,None]*SY
        positive=np.linalg.eigvalsh(hblocks)[:,1]
        ax[0].plot(k,positive/J,label=f'gamma={gamma:g}');bands.extend([[gamma,q,e] for q,e in zip(k,positive)])
    gammas=grid(p["gamma"])
    for L in p["sizes"]:
        energies=[];independent=[]
        for gamma in gammas:
            bdg=np.linalg.eigvalsh(M.xy_bdg(L,gamma,h=field,J=J));e0=-bdg[L:].sum()/2;energies.append(e0/L)
            spin=low_eigensystem(M.xy_spin(L,gamma,h=field,J=J),1,**p["solver"])[0][0] if L<=p["spin_check_max_size"] else None
            if spin is not None and abs(spin-e0)>p["check_tolerance"]:raise ValueError("Spin/BdG energy mismatch")
            ground.append([L,gamma,e0/L,spin/L if spin is not None else ''])
            if spin is not None:independent.append(spin/(L*J))
        ax[1].plot(gammas,np.array(energies)/J,label=f'Open BdG L={L}')
        if independent:ax[1].plot(gammas,independent,'o',ms=3,label=f'Spin ED L={L}')
    ax[0].set(xlabel='Momentum k',ylabel='Positive quasiparticle energy / J',title='XY anisotropy and pairing');ax[0].legend()
    ax[1].set(xlabel='XY anisotropy gamma',ylabel='E0 / (LJ)',title='Spin ED and fermion BdG');ax[1].legend(fontsize=9)
    out.data('xy_anisotropy_quasiparticle_bands',['gamma','k','positive_energy'],bands)
    out.data('xy_spin_bdg_ground_energy',['L','gamma','bdg_E0_per_site','spin_ED_E0_per_site'],ground)
    out.figure('xy_anisotropy_bands_spin_bdg_comparison',fig)
    return dict(min_positive_band_energy=float(min(r[2] for r in bands)),min_ground_energy_per_site=float(min(r[2] for r in ground)))
