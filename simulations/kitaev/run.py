"""Run and plot kitaev; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'kitaev_bdg',
 'title': 'Kitaev 链：BdG 谱与端部零模',
 'chapter': '29-kitaev-chain',
 'method': '开放链 BdG 厄米对角化，并验证粒子—空穴对称性。',
 'parameters': 'L=48；t=1；Δ=0.7；μ=−3…3；Nambu 顺序为全部粒子分量后接全部空穴分量。',
 'reading': '左图看到 |μ|<2 区间的近零能态，右图比较近零子空间在两端与平庸区中的分布。',
 'limits': 'BdG 的正负能量是冗余表示，不是两倍的独立粒子数；端模的存在不自动意味着可容错的实际器件。',
 'order': 6}

def run(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];L=48
    for mu in np.linspace(-3,3,81):
        e,v=np.linalg.eigh(M.kitaev(L,mu));density=abs(v[:L])**2+abs(v[L:])**2
        weight=density[[0,1,-2,-1]].sum(axis=0)
        ax[0].scatter(np.full(len(e),mu),e,c=weight,cmap='magma',vmin=0,vmax=1,s=4,rasterized=True)
        rows.extend([[mu,j,value,w] for j,(value,w) in enumerate(zip(e,weight))])
    for x in (-2,2):ax[0].axvline(x,ls=':',color='#66717f')
    ax[0].set(xlabel='Chemical potential mu / t',ylabel='BdG energy / t',title='Open-chain BdG spectrum',ylim=(-5.2,5.2))
    densityrows=[]
    for mu in (0.,2.7):
        e,v=np.linalg.eigh(M.kitaev(L,mu));idx=np.argsort(abs(e))[:2]
        p=(abs(v[:L,idx])**2+abs(v[L:,idx])**2).sum(axis=1)/2
        ax[1].plot(np.arange(1,L+1),p,'o-',ms=3,label=f'mu/t={mu:g}')
        densityrows.extend([[mu,j+1,value] for j,value in enumerate(p)])
        assert abs(p.sum()-1)<1e-12
    ax[1].set(xlabel='Site j',ylabel='Normalized Nambu subspace density',title='Near-zero boundary density');ax[1].legend()
    out.data('kitaev_bdg_spectrum_edge_weight',['mu','level','energy','edge_weight'],rows)
    out.data('kitaev_near_zero_spatial_density',['mu','site','density'],densityrows)
    out.figure('kitaev_bdg_spectrum_majorana_boundary_density',fig)
