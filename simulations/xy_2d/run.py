"""Run and plot xy_2d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'xy_vortices',
 'title': '二维 XY：涡旋对与对数能量',
 'chapter': '34-xy-bkt',
 'method': '显式离散相位构型、键能求和和闭合回路绕行数。',
 'parameters': 'J=1；开放边界；涡旋对放在半整数坐标；单涡旋 L=16…128。',
 'reading': '左图箭头是自旋方向，圆圈标出由相位绕行算出的正负涡旋；右图对比能量与 lnL 的近线性关系。',
 'limits': '这是指定构型的能量计算，不是热平衡 Monte Carlo；它解释 BKT 的能熵竞争，不从这些静态图确定 TBKT。',
 'order': 11}

def run(out):
    x=np.arange(-24,25);xx,yy=np.meshgrid(x,x);theta=np.arctan2(yy-.5,xx+8.5)-np.arctan2(yy-.5,xx-8.5)
    charge=M.vorticity(theta);nonzero=np.argwhere(abs(charge)>.5)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.8),layout='constrained')
    ax[0].pcolormesh(x,x,M.wrap(theta),cmap='twilight',vmin=-np.pi,vmax=np.pi,shading='auto',rasterized=True)
    skip=(slice(None,None,3),slice(None,None,3));ax[0].quiver(xx[skip],yy[skip],np.cos(theta[skip]),np.sin(theta[skip]),color='#182434',pivot='mid',scale=22)
    for y,j in nonzero:
        ax[0].scatter(x[j]+.5,x[y]+.5,s=160,facecolors='none',edgecolors='white',linewidths=2)
        ax[0].text(x[j]+2,x[y]+2,f'{charge[y,j]:+.0f}',color='black',weight='bold',bbox={'facecolor':'white','alpha':.8,'edgecolor':'none'})
    ax[0].set(xlabel='x (lattice sites)',ylabel='y (lattice sites)',title='Vortex pair and plaquette charge',aspect='equal');ax[0].grid(False)
    sizes=np.array([16,24,32,48,64,96,128]);energies=[]
    for L in sizes:
        a=np.arange(L)-(L-1)/2;X,Y=np.meshgrid(a,a);energies.append(M.xy_energy(np.arctan2(Y,X)))
    energies=np.array(energies);fit=np.polyfit(np.log(sizes[-4:]),energies[-4:],1)
    ax[1].plot(np.log(sizes),energies,'o',label='Discrete open-square vortex');ax[1].plot(np.log(sizes),np.polyval(fit,np.log(sizes)),'--',label=f'Last-4 slope = {fit[0]:.3f}; pi = {np.pi:.3f}')
    ax[1].set(xlabel='ln L',ylabel='Excess vortex energy / J',title='Single-vortex energy scaling');ax[1].legend(fontsize=9)
    out.data('xy_single_vortex_energy_size',['L','log_L','excess_energy'],zip(sizes,np.log(sizes),energies))
    out.data('xy_vortex_pair_phase_field',['x','y','theta'],zip(xx.ravel(),yy.ravel(),M.wrap(theta).ravel()))
    out.data('xy_vortex_pair_plaquette_charge',['x','y','charge'],[[x[j]+.5,x[y]+.5,charge[y,j]] for y,j in nonzero])
    assert sorted(np.round(charge[abs(charge)>.5]).astype(int).tolist())==[-1,1]
    out.figure('xy_vortex_pair_logarithmic_energy',fig)
