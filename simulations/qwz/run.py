"""Run and plot qwz; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'qwz_chern',
 'title': 'QWZ：数值 Chern 数与边缘谱',
 'chapter': '35-chern-models',
 'method': 'Wilson 链变量、解析两带曲率与开放条带；比较不同 Chern 网格。',
 'reading': '相图中的整数由本征态重叠计算；曲率图说明拓扑信息分布在哪里；开放条带中的高边缘权重分支连接体带。',
 'limits': '约定 A=i⟨u|∂u⟩、kx/ky 正向；m=−2,0,2 处能隙闭合，C 未定义，明确不在这些点硬算整数。',
 'order': 12}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t","gap_tolerance");sizes(p["chern_meshes"],minimum=5);sizes([p["curvature_mesh"]],minimum=4)
    sizes([p["strip_width"]],minimum=2);bounded(p["edge_cells"],1,p["strip_width"]//2,"edge_cells")
    grid(p["m"]);grid(p["strip_k"])
    if min(abs(p["curvature_mass"]-v) for v in (-2*p["t"],0,2*p["t"]))<p["gap_tolerance"]:raise ValueError("Curvature map requires an isolated occupied band")


def run(out,p):
    fig,ax=plt.subplots(2,2,figsize=(11.8,8.8),layout='constrained');rows=[];t=p["t"];meshes=p["chern_meshes"];critical=(-2*t,0,2*t);differences=[]
    ms=grid(p["m"])
    for m in ms:
        gap=2*min(abs(m-v) for v in critical)
        values=['']*len(meshes) if gap<2*p["gap_tolerance"] else [M.qwz_chern(float(m),N,t=t,gap_tolerance=p["gap_tolerance"]) for N in meshes]
        rows.append([m,*values,gap])
        if values[0]!='':
            ax[0,0].plot(m,values[-1],'o',color=COLORS[0],ms=3);differences.append(max(values)-min(values))
    for m in critical:
        if min(ms)<=m<=max(ms):ax[0,0].axvline(m,color='#66717f',ls=':')
    ax[0,0].set(xlabel='Mass parameter m',ylabel='Lower-band Chern number',title='Numerical Chern number',yticks=[-1,0,1])
    k=np.linspace(-np.pi,np.pi,p["curvature_mesh"],endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');d=M.qwz_d(kx,ky,p["curvature_mass"],t=t)
    dx=t*np.stack([np.cos(kx),np.zeros_like(kx),-np.sin(kx)],axis=-1);dy=t*np.stack([np.zeros_like(ky),np.cos(ky),-np.sin(ky)],axis=-1)
    norm=np.linalg.norm(d,axis=-1)
    curvature=np.sum(d*np.cross(dx,dy),axis=-1)/(2*norm**3)
    image=ax[0,1].pcolormesh(k,k,curvature.T,cmap='RdBu_r',shading='auto',rasterized=True);fig.colorbar(image,ax=ax[0,1],label='Lower-band curvature',shrink=.85)
    ax[0,1].set(xlabel='kx',ylabel='ky',title=f'Berry curvature (m={p["curvature_mass"]:g})',aspect='equal')
    striprows=[];edge=2*p["edge_cells"]
    for q in grid(p["strip_k"]):
        e,v=np.linalg.eigh(M.qwz_strip(q,p["strip_mass"],width=p["strip_width"],t=t))
        weight=(abs(v[:edge])**2).sum(axis=0)+(abs(v[-edge:])**2).sum(axis=0)
        ax[1,0].scatter(np.full(len(e),q),e,c=weight,cmap='magma',vmin=0,vmax=1,s=5,rasterized=True);striprows.extend([[q,j,value,w] for j,(value,w) in enumerate(zip(e,weight))])
    ax[1,0].set(xlabel='Periodic momentum kx',ylabel='Strip energy',title=f'Open strip (m={p["strip_mass"]:g})')
    ax[1,1].plot(ms,[r[-1] for r in rows]);ax[1,1].set(xlabel='Mass parameter m',ylabel='Bulk direct gap',title='Bulk gap closing')
    out.data('qwz_chern_mass_scan',['m',*[f'chern_N{N}' for N in meshes],'analytic_bulk_gap'],rows)
    out.data('qwz_lower_band_berry_curvature',['kx','ky','curvature'],zip(kx.ravel(),ky.ravel(),curvature.ravel()))
    out.data('qwz_strip_spectrum_edge_weight',['kx','level','energy','edge_weight'],striprows)
    out.figure('qwz_chern_curvature_strip_edge_spectrum',fig)
    return dict(min_bulk_gap=float(min(r[-1] for r in rows)),max_chern_mesh_difference=float(max(differences,default=0.)),valid_chern_points=len(differences))
