"""Run and plot haldane; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'haldane_chern',
 'title': 'Haldane：谷质量与拓扑相图',
 'chapter': '35-chern-models',
 'method': '蜂窝周期胞规范的 2×2 Bloch 本征态；数值链变量 Chern 与谷质量相界比较。',
 'parameters': 't1=1、t2=0.15；φ=π/2 时扫描子格势 M；C 网格 39 与 63，均为 3 的倍数以包含 K 点。',
 'reading': '左图是谷质量给出的相图，标记是独立本征态计算；右图比较质量变号、直接隙闭合与数值 Chern 的改变。',
 'limits': '相图颜色来自解析谷质量判据，标记和右图离散点才是数值 Chern；d0 在 φ=π/2 为零，符号由本教程明确的次近邻方向与 Berry 约定固定。',
 'order': 13}

def run(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.8),layout='constrained');t2=.15;crit=3*np.sqrt(3)*t2
    phis=np.linspace(-np.pi,np.pi,241);masses=np.linspace(-1.4,1.4,241);P,MM=np.meshgrid(phis,masses,indexing='xy')
    phase=(np.sign(MM-crit*np.sin(P))-np.sign(MM+crit*np.sin(P)))/2
    valid=(abs(MM-crit*np.sin(P))>1e-9)&(abs(MM+crit*np.sin(P))>1e-9)
    phase=np.where(valid,phase,np.nan)
    image=ax[0].pcolormesh(phis,masses,phase,cmap='RdBu_r',vmin=-1,vmax=1,shading='auto',rasterized=True)
    ax[0].plot(phis,crit*np.sin(phis),'k--',lw=1);ax[0].plot(phis,-crit*np.sin(phis),'k--',lw=1)
    checks=[]
    for phi in (-np.pi/2,np.pi/2):
        for mass in (-1.,0.,1.):
            c=M.haldane_chern(mass,39,t2,phi);checks.append([mass,phi,c]);ax[0].scatter(phi,mass,c='white',s=100,edgecolors='black');ax[0].text(phi+.1,mass,f'{int(np.rint(c))}',fontsize=10)
    ax[0].set(xlabel='Next-neighbor phase phi',ylabel='Sublattice potential M',title='Valley-mass phase diagram');fig.colorbar(image,ax=ax[0],ticks=[-1,0,1],label='Lower-band Chern',shrink=.8)
    rows=[]
    for mass in np.linspace(-1.3,1.3,53):
        c39=M.haldane_chern(float(mass),39);c63=M.haldane_chern(float(mass),63);assert abs(c39-c63)<1e-10
        gap=2*min(abs(mass+crit),abs(mass-crit));rows.append([mass,c39,c63,gap]);ax[1].plot(mass,c63,'o',color=COLORS[0],ms=3)
    ax[1].set(xlabel='Sublattice potential M',ylabel='Numerical Chern number',title='Mass scan at phi = pi/2',yticks=[-1,0,1])
    other=ax[1].twinx();other.plot([r[0] for r in rows],[r[3] for r in rows],color=COLORS[1],ls='--');other.set_ylabel('Dirac-point direct gap',color=COLORS[1]);other.grid(False)
    for m in (-crit,crit):ax[1].axvline(m,color='#66717f',ls=':')
    out.data('haldane_chern_sublattice_mass',['M','chern_N39','chern_N63','dirac_point_gap'],rows)
    out.data('haldane_chern_phase_checks',['M','phi','numerical_chern'],checks)
    out.data('haldane_valley_mass_phase_map',['phi','M','analytic_chern'],((p,m,float(c) if np.isfinite(c) else '') for p,m,c in zip(P[::4,::4].ravel(),MM[::4,::4].ravel(),phase[::4,::4].ravel())))
    out.figure('haldane_valley_mass_chern_phase_diagram',fig)
