"""Run and plot anderson_1d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M
from scipy.linalg import eigh_tridiagonal

CASE = {'key': 'anderson_1d',
 'title': 'Anderson 链：随机波函数与 IPR',
 'chapter': '19-disorder',
 'method': '三对角本征求解；32 个独立无序样本并比较三个尺寸。',
 'parameters': 't=1；开链 L=64,128,256；W=0,0.5,1,2,4,6；wj 均匀分布于 [−W/2,W/2]；种子 '
               '41000+1000L+100W+sample。',
 'reading': '左图是单个样本带中心附近态的对数概率；右图是带中心附近 8 个态的平均 IPR，再对样本平均。误差条为样本均值标准误。',
 'limits': '有限尺寸和有限样本仅展示局域化趋势，不从这张图拟合普遍临界点或声称发现一维金属相。左图概率在 10⁻¹⁶ 处设置显示下限，CSV 中保留未裁剪数值。',
 'order': 5}

def run(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];wave=[]
    for W in (.5,2.,6.):
        rng=np.random.default_rng(42128);onsite,offdiag=M.hamiltonian_diagonals(128,W,rng)
        e,v=eigh_tridiagonal(onsite,offdiag);idx=np.argmin(abs(e));p=abs(v[:,idx])**2
        ax[0].semilogy(np.arange(128),np.maximum(p,1e-16),label=f'W/t={W:g}')
        wave.extend([[W,j,e[idx],value] for j,value in enumerate(p)])
    for L in (64,128,256):
        ws=[0,.5,1,2,4,6];means=[];errors=[]
        for W in ws:
            values=[]
            for sample in range(32):
                seed=41000+1000*L+int(100*W)+sample;rng=np.random.default_rng(seed)
                onsite,offdiag=M.hamiltonian_diagonals(L,W,rng)
                e,v=eigh_tridiagonal(onsite,offdiag,select='i',select_range=(L//2-4,L//2+3))
                ipr=float(np.mean(M.inverse_participation_ratio(v)));values.append(ipr)
                rows.append([L,W,sample,seed,ipr])
            means.append(np.mean(values));errors.append(np.std(values,ddof=1)/np.sqrt(len(values)))
        ax[1].errorbar(ws,means,yerr=errors,marker='o',capsize=3,label=f'L={L}')
    ax[0].set(xlabel='Site j',ylabel='Probability (log scale)',title='One sample: disorder strengths');ax[0].legend()
    ax[1].set(xlabel='Disorder width W / t',ylabel='Mean IPR near E = 0',title='Disorder-averaged IPR');ax[1].legend()
    out.data('anderson_sample_wavefunctions',['W','site','energy','probability'],wave)
    out.data('anderson_ipr_disorder_samples',['L','W','sample','seed','mean_ipr_8_states'],rows)
    out.figure('anderson_wavefunctions_ipr_size_scaling',fig)
