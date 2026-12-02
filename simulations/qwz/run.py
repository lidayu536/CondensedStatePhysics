"""Run and plot qwz; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'qwz_chern',
 'title': 'QWZ：数值 Chern 数与边缘谱',
 'chapter': '35-chern-models',
 'method': '周期网格 Wilson 链变量（FHS 结构）、两带解析曲率及开放条带对角化。',
 'parameters': 'H=sin kx σx+sin ky σy+(m+cos kx+cos ky)σz；C 网格 31 与 51；条带宽 24。',
 'reading': '相图中的整数由本征态重叠计算；曲率图说明拓扑信息分布在哪里；开放条带中的高边缘权重分支连接体带。',
 'limits': '约定 A=i⟨u|∂u⟩、kx/ky 正向；m=−2,0,2 处能隙闭合，C 未定义，明确不在这些点硬算整数。',
 'order': 12}

def run(out):
    fig,ax=plt.subplots(2,2,figsize=(11.8,8.8),layout='constrained');rows=[]
    ms=np.linspace(-3,3,61)
    for m in ms:
        if min(abs(m-v) for v in (-2,0,2))<1e-9:
            rows.append([m,'','',0]);continue
        c31=M.qwz_chern(float(m),31);c51=M.qwz_chern(float(m),51);assert abs(c31-c51)<1e-10
        gap=2*min(abs(m+2),abs(m),abs(m-2));rows.append([m,c31,c51,gap]);ax[0,0].plot(m,c51,'o',color=COLORS[0],ms=3)
    for m in (-2,0,2):ax[0,0].axvline(m,color='#66717f',ls=':')
    ax[0,0].set(xlabel='Mass parameter m',ylabel='Lower-band Chern number',title='Numerical Chern number',yticks=[-1,0,1])
    k=np.linspace(-np.pi,np.pi,101,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');d=M.qwz_d(kx,ky,-1)
    dx=np.stack([np.cos(kx),np.zeros_like(kx),-np.sin(kx)],axis=-1);dy=np.stack([np.zeros_like(ky),np.cos(ky),-np.sin(ky)],axis=-1)
    curvature=np.sum(d*np.cross(dx,dy),axis=-1)/(2*np.linalg.norm(d,axis=-1)**3)
    image=ax[0,1].pcolormesh(k,k,curvature.T,cmap='RdBu_r',shading='auto',rasterized=True);fig.colorbar(image,ax=ax[0,1],label='Lower-band curvature',shrink=.85)
    ax[0,1].set(xlabel='kx',ylabel='ky',title='Berry curvature (m = -1)',aspect='equal')
    striprows=[]
    for q in np.linspace(-np.pi,np.pi,101):
        e,v=np.linalg.eigh(M.qwz_strip(q,-1));weight=abs(v[:4])**2+abs(v[-4:])**2;weight=weight.sum(axis=0)
        ax[1,0].scatter(np.full(len(e),q),e,c=weight,cmap='magma',vmin=0,vmax=1,s=5,rasterized=True);striprows.extend([[q,j,value,w] for j,(value,w) in enumerate(zip(e,weight))])
    ax[1,0].set(xlabel='Periodic momentum kx',ylabel='Strip energy',title='Open-strip edge spectrum')
    ax[1,1].plot(ms,[2*min(abs(m+2),abs(m),abs(m-2)) for m in ms]);ax[1,1].set(xlabel='Mass parameter m',ylabel='Bulk direct gap',title='Bulk gap closing')
    out.data('qwz_chern_mass_scan',['m','chern_N31','chern_N51','analytic_bulk_gap'],rows)
    out.data('qwz_lower_band_berry_curvature',['kx','ky','curvature'],zip(kx.ravel(),ky.ravel(),curvature.ravel()))
    out.data('qwz_strip_spectrum_edge_weight',['kx','level','energy','edge_weight'],striprows)
    out.figure('qwz_chern_curvature_strip_edge_spectrum',fig)
