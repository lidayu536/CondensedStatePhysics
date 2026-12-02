"""Run and plot ssh; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'ssh_open',
 'title': 'SSH 开链：端态与有限尺寸劈裂',
 'chapter': '28-ssh-boundaries',
 'method': '开放 24 胞实空间矩阵对角化，按两端权重着色。',
 'parameters': 't2=1；t1/t2=0.2…1.8；48 个无自旋轨道；无交错势。',
 'reading': '左图中间隙内的分支在弱胞内键侧出现；右图比较最靠近零能的两态子空间密度，避免简并态基底任意性。',
 'limits': '固定截断 A1−B1…AN−BN；色彩只标边缘权重；小非零劈裂不是拓扑相消失的证据。',
 'order': 4}

def run(out):
    ratios=np.linspace(.2,1.8,65);rows=[];fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    for r in ratios:
        e,v=np.linalg.eigh(M.ssh(24,r,1));weight=np.abs(v[[0,1,-2,-1]])**2;weight=weight.sum(axis=0)
        ax[0].scatter(np.full(len(e),r),e,c=weight,vmin=0,vmax=1,cmap='magma',s=5,rasterized=True)
        rows.extend([[r,i,x,w] for i,(x,w) in enumerate(zip(e,weight))])
    ax[0].axvline(1,ls=':',color='#66717f');ax[0].set(xlabel='t1 / t2',ylabel='Energy / t2',title='Open SSH spectrum (edge weight)')
    density=[]
    for r in (.5,1.5):
        e,v=np.linalg.eigh(M.ssh(24,r,1));idx=np.argsort(abs(e))[:2];p=(abs(v[:,idx])**2).sum(axis=1)/2
        ax[1].plot(np.arange(1,49),p,'o-',ms=3,label=f't1/t2={r:g}')
        density.extend([[r,j+1,x] for j,x in enumerate(p)])
        assert abs(p.sum()-1)<1e-12
    ax[1].set(xlabel='Orbital index',ylabel='Normalized two-state density',title='Near-zero spatial density');ax[1].legend()
    out.data('ssh_open_spectrum_edge_weight',['t1_over_t2','level','energy','edge_weight'],rows)
    out.data('ssh_near_zero_subspace_density',['t1_over_t2','orbital','density'],density)
    out.figure('ssh_open_spectrum_boundary_density',fig)
