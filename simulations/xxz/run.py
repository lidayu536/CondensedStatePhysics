"""Run and plot xxz; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'xxz_ed',
 'title': 'XXZ：基态能量与自旋关联',
 'chapter': '27-spin-chains',
 'method': '在指定总 Sz 扇区构造稀疏矩阵，计算低能谱和关联。',
 'reading': '左图跟随基态能量，右图关联函数的交错符号反映反铁磁关联。',
 'limits': '只求一个磁化扇区，不扫描 Δ<−1 的铁磁基态；有限链的关联不等于无限链的长程序。',
 'order': 2}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J");sizes(p["sizes"]+[p["correlation_size"]],minimum=3 if p["periodic"] else 2);solver(p["solver"]);grid(p["delta"])
    if p["nup"] is not None:
        for L in p["sizes"]+[p["correlation_size"]]:bounded(p["nup"],0,L,"nup")
    if p["max_distance"] is not None:bounded(p["max_distance"],1,p["correlation_size"]-1,"max_distance")


from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J");sizes(p["sizes"]+[p["correlation_size"]],minimum=3);solver(p["solver"]);grid(p["delta"])
    if p["nup"] is not None:
        for L in p["sizes"]+[p["correlation_size"]]:bounded(p["nup"],0,L,"nup")
    if p["max_distance"] is not None:bounded(p["max_distance"],1,p["correlation_size"]-1,"max_distance")


def run(out,p):
    from simulations.common.numerics import low_eigensystem
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];J=p["J"]
    for L in p["sizes"]:
        ds=grid(p["delta"]);energies=[]
        for d in ds:
            h,basis=M.xxz(L,d,nup=p["nup"],periodic=p["periodic"],J=J,h=p["h"])
            e,v=low_eigensystem(h,min(2,len(basis)),**p["solver"])
            gap=e[1]-e[0] if len(e)>1 else ''
            energies.append(e[0]/L);rows.append([L,d,e[0]/L,gap])
        ax[0].plot(ds,np.array(energies)/J,label=f'L={L}')
    ax[0].set(xlabel=r'Anisotropy $\Delta$',ylabel='E0 / (LJ)',title='Ground energy (fixed sector)');ax[0].legend()
    correlations=[];L=p["correlation_size"];maximum=p["max_distance"] if p["max_distance"] is not None else L//2
    for d in p["correlation_delta"]:
        h,basis=M.xxz(L,d,nup=p["nup"],periodic=p["periodic"],J=J,h=p["h"]);e,v=low_eigensystem(h,1,**p["solver"]);prob=abs(v[:,0])**2
        z=np.array([[.5-((s>>j)&1) for s in basis] for j in range(L)])
        corr=[]
        for r in range(maximum+1):
            sites=range(L) if p["periodic"] else range(L-r)
            corr.append(np.mean([np.dot(prob,z[j]*z[(j+r)%L]) for j in sites]))
        ax[1].plot(np.arange(len(corr)),corr,'o-',label=f'Delta={d:g}')
        correlations.extend([[d,r,c] for r,c in enumerate(corr)])
    ax[1].axhline(0,color='#66717f',lw=.8);ax[1].set(xlabel='Separation r (sites)',ylabel=r'$\langle S^z_jS^z_{j+r}\rangle$',title='Finite-chain spin correlations');ax[1].legend()
    out.data('xxz_ground_state_scan',['L','delta','E0_per_site','sector_gap'],rows)
    out.data('xxz_spin_correlations',['delta','distance','correlation_zz'],correlations)
    out.figure('xxz_energy_spin_correlations',fig)
    return dict(min_energy_per_site=float(min(r[2] for r in rows)),nearest_neighbor_correlation=float(next(r[2] for r in correlations if r[1]==1)))
