"""Run and plot ssh; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'ssh_open',
 'title': 'SSH 开链：端态与有限尺寸劈裂',
 'chapter': '28-ssh-boundaries',
 'method': '实空间矩阵对角化；边界、晶胞、交错势和选态由配置控制。',
 'reading': '左图中间隙内的分支在弱胞内键侧出现；右图比较最靠近零能的两态子空间密度，避免简并态基底任意性。',
 'limits': '固定截断 A1−B1…AN−BN；色彩只标边缘权重；小非零劈裂不是拓扑相消失的证据。',
 'order': 4}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t2","cells","check_tolerance");bounded(p["edge_orbitals"],1,p["cells"],"edge_orbitals")
    bounded(p["density_states"],1,2*p["cells"],"density_states");grid(p["ratios"])
    if p["periodic"] and p["cells"]<2:raise ValueError("Periodic SSH requires at least two cells")


from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t2","cells","check_tolerance");bounded(p["edge_orbitals"],1,p["cells"],"edge_orbitals")
    bounded(p["density_states"],1,2*p["cells"],"density_states");grid(p["ratios"])
    if p["periodic"] and p["cells"]<2:raise ValueError("Periodic SSH requires at least two cells")


def run(out,p):
    ratios=grid(p["ratios"]);rows=[];fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    cells=p["cells"];t2=p["t2"];edge=p["edge_orbitals"];N=2*cells;minimum=[]
    for r in ratios:
        e,v=np.linalg.eigh(M.ssh(cells,r*t2,t2,p["staggered"],periodic=p["periodic"]))
        weight=(abs(v[:edge])**2).sum(axis=0)+(abs(v[-edge:])**2).sum(axis=0)
        ax[0].scatter(np.full(len(e),r),e/t2,c=weight,vmin=0,vmax=1,cmap='magma',s=5,rasterized=True)
        rows.extend([[r,i,x,w] for i,(x,w) in enumerate(zip(e,weight))]);minimum.append(np.min(abs(e)))
    if p["staggered"]==0:
        for critical in (-1,1):
            if min(ratios)<=critical<=max(ratios):ax[0].axvline(critical,ls=':',color='#66717f')
    ax[0].set(xlabel='t1 / t2',ylabel='Energy / t2',title=f'SSH spectrum (periodic={p["periodic"]})')
    density=[]
    for r in p["density_ratios"]:
        e,v=np.linalg.eigh(M.ssh(cells,r*t2,t2,p["staggered"],periodic=p["periodic"]))
        idx=np.argsort(abs(e))[:p["density_states"]];prob=(abs(v[:,idx])**2).mean(axis=1)
        ax[1].plot(np.arange(1,N+1),prob,'o-',ms=3,label=f't1/t2={r:g}')
        density.extend([[r,j+1,x] for j,x in enumerate(prob)])
        if abs(prob.sum()-1)>p["check_tolerance"]:raise ValueError("Density normalization failed")
    ax[1].set(xlabel='Orbital index',ylabel='Normalized subspace density',title='Near-zero spatial density');ax[1].legend()
    out.data('ssh_open_spectrum_edge_weight',['t1_over_t2','level','energy','edge_weight'],rows)
    out.data('ssh_near_zero_subspace_density',['t1_over_t2','orbital','density'],density)
    out.figure('ssh_open_spectrum_boundary_density',fig)
    return dict(min_abs_energy=float(min(minimum)),max_edge_weight=float(max(r[3] for r in rows)))
