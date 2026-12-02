"""Run and plot anderson_1d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M
from scipy.linalg import eigh_tridiagonal

CASE = {'key': 'anderson_1d',
 'title': 'Anderson 链：随机波函数与 IPR',
 'chapter': '19-disorder',
 'method': '三对角本征求解；按目标能量选态，对独立无序样本统计。',
 'reading': '左图是单个样本带中心附近态的对数概率；右图是带中心附近 8 个态的平均 IPR，再对样本平均。误差条为样本均值标准误。',
 'limits': '有限尺寸和有限样本仅展示局域化趋势，不从这张图拟合普遍临界点或声称发现一维金属相。左图概率在 10⁻¹⁶ 处设置显示下限，CSV 中保留未裁剪数值。',
 'order': 5}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t","samples","states_per_sample","display_probability_floor");positive(p,"seed","wave_seed",zero=True)
    sizes(p["sizes"]+[p["wave_size"]])
    if p["states_per_sample"]>min(p["sizes"]):raise ValueError("Too many selected eigenstates")
    if min(p["disorder"]+p["wave_disorder"])<0:raise ValueError("Disorder widths must be nonnegative")
    if p["display_probability_floor"]>=1:raise ValueError("Probability floor must be below one")


def run(out,p):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];wave=[];t=p["t"]
    for W in p["wave_disorder"]:
        rng=np.random.default_rng(p["wave_seed"]);onsite,offdiag=M.hamiltonian_diagonals(p["wave_size"],W,rng,t=t)
        e,v=eigh_tridiagonal(onsite,offdiag);idx=np.argmin(abs(e-p["target_energy"]));prob=abs(v[:,idx])**2
        ax[0].semilogy(np.arange(p["wave_size"]),np.maximum(prob,p["display_probability_floor"]),label=f'W/t={W/t:g}')
        wave.extend([[W,j,e[idx],value] for j,value in enumerate(prob)])
    means_all=[]
    for L in p["sizes"]:
        means=[];errors=[]
        for wi,W in enumerate(p["disorder"]):
            values=[]
            for sample in range(p["samples"]):
                seed=int(np.random.SeedSequence([p["seed"],L,wi,sample]).generate_state(1)[0]);rng=np.random.default_rng(seed)
                onsite,offdiag=M.hamiltonian_diagonals(L,W,rng,t=t)
                # Select by energy distance, not by a fixed half-filled index.
                e,v=eigh_tridiagonal(onsite,offdiag);idx=np.argsort(abs(e-p["target_energy"]))[:p["states_per_sample"]]
                ipr=float(np.mean(M.inverse_participation_ratio(v[:,idx])));values.append(ipr);rows.append([L,W,sample,seed,ipr])
            means.append(np.mean(values));errors.append(np.std(values,ddof=1)/np.sqrt(len(values)) if len(values)>1 else 0.)
        means_all.extend(means);ax[1].errorbar(np.array(p["disorder"])/t,means,yerr=errors,marker='o',capsize=3,label=f'L={L}')
    ax[0].set(xlabel='Site j',ylabel='Probability (log scale)',title='One seeded disorder sample');ax[0].legend()
    ax[1].set(xlabel='Disorder width W / t',ylabel='Mean IPR near target energy',title='Disorder-averaged IPR');ax[1].legend()
    out.data('anderson_sample_wavefunctions',['W','site','energy','probability'],wave)
    out.data('anderson_ipr_disorder_samples',['L','W','sample','seed','mean_ipr_selected_states'],rows)
    out.figure('anderson_wavefunctions_ipr_size_scaling',fig)
    return dict(min_mean_ipr=float(min(means_all)),max_mean_ipr=float(max(means_all)))
