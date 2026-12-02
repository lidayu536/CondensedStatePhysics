"""Run and plot kitaev; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'kitaev_bdg',
 'title': 'Kitaev 链：BdG 谱与端部零模',
 'chapter': '29-kitaev-chain',
 'method': '可选开放或周期 BdG 矩阵的厄米对角化与近零密度。',
 'reading': '左图看到 |μ|<2 区间的近零能态，右图比较近零子空间在两端与平庸区中的分布。',
 'limits': 'BdG 的正负能量是冗余表示，不是两倍的独立粒子数；端模的存在不自动意味着可容错的实际器件。',
 'order': 6}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t","check_tolerance");sizes([p["L"]],minimum=3 if p["periodic"] else 2);grid(p["mu"])
    bounded(p["edge_sites"],1,p["L"]//2,"edge_sites");bounded(p["density_states"],1,2*p["L"],"density_states")


from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t","check_tolerance");sizes([p["L"]],minimum=3);grid(p["mu"])
    bounded(p["edge_sites"],1,p["L"]//2,"edge_sites");bounded(p["density_states"],1,2*p["L"],"density_states")


def run(out,p):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];L=p["L"];t=p["t"];edge=p["edge_sites"];minimum=[]
    for mu in grid(p["mu"]):
        e,v=np.linalg.eigh(M.kitaev(L,mu,t=t,delta=p["delta"],periodic=p["periodic"]))
        density=abs(v[:L])**2+abs(v[L:])**2;weight=density[:edge].sum(axis=0)+density[-edge:].sum(axis=0)
        ax[0].scatter(np.full(len(e),mu/t),e/t,c=weight,cmap='magma',vmin=0,vmax=1,s=4,rasterized=True)
        rows.extend([[mu,j,value,w] for j,(value,w) in enumerate(zip(e,weight))]);minimum.append(np.min(abs(e)))
    mus=grid(p["mu"])/t
    for x in (-2,2):
        if min(mus)<=x<=max(mus):ax[0].axvline(x,ls=':',color='#66717f')
    ax[0].set(xlabel='Chemical potential mu / t',ylabel='BdG energy / t',title=f'BdG spectrum (periodic={p["periodic"]})')
    densityrows=[]
    for mu in p["density_mu"]:
        e,v=np.linalg.eigh(M.kitaev(L,mu,t=t,delta=p["delta"],periodic=p["periodic"]));idx=np.argsort(abs(e))[:p["density_states"]]
        prob=(abs(v[:L,idx])**2+abs(v[L:,idx])**2).mean(axis=1)
        ax[1].plot(np.arange(1,L+1),prob,'o-',ms=3,label=f'mu/t={mu/t:g}')
        densityrows.extend([[mu,j+1,value] for j,value in enumerate(prob)])
        if abs(prob.sum()-1)>p["check_tolerance"]:raise ValueError("Density normalization failed")
    ax[1].set(xlabel='Site j',ylabel='Normalized Nambu subspace density',title='Near-zero spatial density');ax[1].legend()
    out.data('kitaev_bdg_spectrum_edge_weight',['mu','level','energy','edge_weight'],rows)
    out.data('kitaev_near_zero_spatial_density',['mu','site','density'],densityrows)
    out.figure('kitaev_bdg_spectrum_majorana_boundary_density',fig)
    return dict(min_abs_energy=float(min(minimum)),max_edge_weight=float(max(r[3] for r in rows)))
