"""Run and plot xy_2d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'xy_vortices',
 'title': '二维 XY：涡旋对与对数能量',
 'chapter': '34-xy-bkt',
 'method': '指定涡旋相位构型、离散键能与绕行数；拟合单涡旋能量。',
 'reading': '左图箭头是自旋方向，圆圈标出由相位绕行算出的正负涡旋；右图对比能量与 lnL 的近线性关系。',
 'limits': '这是指定构型的能量计算，不是热平衡 Monte Carlo；它解释 BKT 的能熵竞争，不从这些静态图确定 TBKT。',
 'order': 11}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J","pair_radius","quiver_stride");sizes(p["sizes"],minimum=4)
    if len(set(p["sizes"]))!=len(p["sizes"]) or p["sizes"]!=sorted(p["sizes"]):raise ValueError("Vortex sizes must be distinct and sorted")
    bounded(p["fit_last_points"],2,len(p["sizes"]),"fit_last_points")
    if len(p["positions"])!=len(p["charges"]) or any(len(v)!=2 for v in p["positions"]):raise ValueError("Each vortex needs one 2D position and integer charge")
    if len(p["single_offset"])!=2:raise ValueError("single_offset needs two coordinates")
    for cx,cy in p["positions"]:
        if max(abs(cx),abs(cy))>=p["pair_radius"]:raise ValueError("Vortex cores must be inside the grid")
        if float(cx).is_integer() and float(cy).is_integer():raise ValueError("Vortex core must not coincide with a sampled site")
    for L in p["sizes"]:
        a=np.arange(L)-(L-1)/2
        if all(np.any(a==v) for v in p["single_offset"]):raise ValueError("Single-vortex core coincides with a sampled site")


def run(out,p):
    x=np.arange(-p["pair_radius"],p["pair_radius"]+1);xx,yy=np.meshgrid(x,x);theta=np.full(xx.shape,p["phase_offset"],dtype=float)
    for (cx,cy),charge in zip(p["positions"],p["charges"]):theta+=charge*np.arctan2(yy-cy,xx-cx)
    winding=M.vorticity(theta);nonzero=np.argwhere(abs(winding)>.5)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.8),layout='constrained')
    ax[0].pcolormesh(x,x,M.wrap(theta),cmap='twilight',vmin=-np.pi,vmax=np.pi,shading='auto',rasterized=True)
    skip=(slice(None,None,p["quiver_stride"]),slice(None,None,p["quiver_stride"]));ax[0].quiver(xx[skip],yy[skip],np.cos(theta[skip]),np.sin(theta[skip]),color='#182434',pivot='mid',scale=22)
    for y,j in nonzero:
        ax[0].scatter(x[j]+.5,x[y]+.5,s=160,facecolors='none',edgecolors='white',linewidths=2)
        ax[0].text(x[j]+2,x[y]+2,f'{winding[y,j]:+.0f}',color='black',weight='bold',bbox={'facecolor':'white','alpha':.8,'edgecolor':'none'})
    ax[0].set(xlabel='x (lattice sites)',ylabel='y (lattice sites)',title='Imposed vortices and winding',aspect='equal');ax[0].grid(False)
    lengths=np.array(p["sizes"]);energies=[]
    for L in lengths:
        a=np.arange(L)-(L-1)/2;X,Y=np.meshgrid(a,a)
        phase=p["single_charge"]*np.arctan2(Y-p["single_offset"][1],X-p["single_offset"][0])+p["phase_offset"]
        energies.append(M.xy_energy(phase,J=p["J"]))
    energies=np.array(energies);n=p["fit_last_points"];fit=np.polyfit(np.log(lengths[-n:]),energies[-n:],1)
    ax[1].plot(np.log(lengths),energies/p["J"],'o',label='Discrete open-square vortex')
    ax[1].plot(np.log(lengths),np.polyval(fit,np.log(lengths))/p["J"],'--',label=f'Fit slope/J={fit[0]/p["J"]:.3f}; pi*q^2={np.pi*p["single_charge"]**2:.3f}')
    ax[1].set(xlabel='ln L',ylabel='Excess vortex energy / J',title='Single-vortex energy scaling');ax[1].legend(fontsize=9)
    out.data('xy_single_vortex_energy_size',['L','log_L','excess_energy'],zip(lengths,np.log(lengths),energies))
    out.data('xy_vortex_pair_phase_field',['x','y','theta'],zip(xx.ravel(),yy.ravel(),M.wrap(theta).ravel()))
    out.data('xy_vortex_pair_plaquette_charge',['x','y','charge'],[[x[j]+.5,x[y]+.5,winding[y,j]] for y,j in nonzero])
    out.figure('xy_vortex_pair_logarithmic_energy',fig)
    return dict(vortex_log_energy_slope=float(fit[0]),detected_vortex_plaquettes=int(len(nonzero)))
