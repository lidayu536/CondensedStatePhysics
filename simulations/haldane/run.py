"""Run and plot haldane; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'haldane_chern',
 'title': 'Haldane：谷质量与拓扑相图',
 'chapter': '35-chern-models',
 'method': '蜂窝周期胞规范的本征态 Chern，与解析谷质量相界比较。',
 'reading': '左图是谷质量给出的相图，标记是独立本征态计算；右图比较质量变号、直接隙闭合与数值 Chern 的改变。',
 'limits': '相图颜色来自解析谷质量判据，标记和右图离散点才是数值 Chern；d0 在 φ=π/2 为零，符号由本教程明确的次近邻方向与 Berry 约定固定。',
 'order': 13}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t1","gap_tolerance","phase_data_stride");sizes(p["chern_meshes"],minimum=6)
    for field in ("phase_phi","phase_mass","mass"):
        values=grid(p[field])
        if len(values)<2 or np.any(np.diff(values)<=0):raise ValueError(field+" must increase strictly")


def run(out,p):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.8),layout='constrained');crit=3*np.sqrt(3)*p["t2"];meshes=p["chern_meshes"]
    phis=grid(p["phase_phi"]);masses=grid(p["phase_mass"]);P,MM=np.meshgrid(phis,masses,indexing='xy')
    phase=(np.sign(MM-crit*np.sin(P))-np.sign(MM+crit*np.sin(P)))/2
    valid=(abs(MM-crit*np.sin(P))>p["gap_tolerance"])&(abs(MM+crit*np.sin(P))>p["gap_tolerance"]);phase=np.where(valid,phase,np.nan)
    image=ax[0].pcolormesh(phis,masses,phase,cmap='RdBu_r',vmin=-1,vmax=1,shading='auto',rasterized=True)
    ax[0].plot(phis,crit*np.sin(phis),'k--',lw=1);ax[0].plot(phis,-crit*np.sin(phis),'k--',lw=1);checks=[]
    def chern(mass,N,phi):
        return M.haldane_chern(mass,N,p["t2"],phi,t1=p["t1"],gap_tolerance=p["gap_tolerance"])
    for phi in p["check_phis"]:
        for mass in p["check_masses"]:
            gap=2*min(abs(mass+crit*np.sin(phi)),abs(mass-crit*np.sin(phi)))
            if gap<2*p["gap_tolerance"]:checks.append([mass,phi,'']);continue
            c=chern(mass,meshes[0],phi);checks.append([mass,phi,c])
            ax[0].scatter(phi,mass,c='white',s=100,edgecolors='black');ax[0].text(phi+.1,mass,f'{int(np.rint(c))}',fontsize=10)
    ax[0].set(xlabel='Next-neighbor phase phi',ylabel='Sublattice potential M',title='Valley-mass phase diagram');fig.colorbar(image,ax=ax[0],ticks=[-1,0,1],label='Lower-band Chern',shrink=.8)
    rows=[];differences=[]
    for mass in grid(p["mass"]):
        gap=2*min(abs(mass+crit*np.sin(p["phi"])),abs(mass-crit*np.sin(p["phi"])))
        values=['']*len(meshes) if gap<2*p["gap_tolerance"] else [chern(float(mass),N,p["phi"]) for N in meshes]
        rows.append([mass,*values,gap])
        if values[0]!='':
            differences.append(max(values)-min(values));ax[1].plot(mass,values[-1],'o',color=COLORS[0],ms=3)
    ax[1].set(xlabel='Sublattice potential M',ylabel='Numerical Chern number',title=f'Mass scan (phi={p["phi"]:.3f})',yticks=[-1,0,1])
    other=ax[1].twinx();other.plot([r[0] for r in rows],[r[-1] for r in rows],color=COLORS[1],ls='--');other.set_ylabel('Dirac-point direct gap',color=COLORS[1]);other.grid(False)
    for m in (-crit*np.sin(p["phi"]),crit*np.sin(p["phi"])):
        if min(r[0] for r in rows)<=m<=max(r[0] for r in rows):ax[1].axvline(m,color='#66717f',ls=':')
    out.data('haldane_chern_sublattice_mass',['M',*[f'chern_N{N}' for N in meshes],'dirac_point_gap'],rows)
    out.data('haldane_chern_phase_checks',['M','phi','numerical_chern'],checks)
    s=p["phase_data_stride"]
    out.data('haldane_valley_mass_phase_map',['phi','M','analytic_chern'],((q,m,float(c) if np.isfinite(c) else '') for q,m,c in zip(P[::s,::s].ravel(),MM[::s,::s].ravel(),phase[::s,::s].ravel())))
    out.figure('haldane_valley_mass_chern_phase_diagram',fig)
    return dict(min_dirac_point_gap=float(min(r[-1] for r in rows)),max_chern_mesh_difference=float(max(differences,default=0.)),valid_chern_points=len(differences))
