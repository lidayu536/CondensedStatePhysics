"""Run and plot square_lattice; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'square_lattice',
 'title': '二维方格：费米面与 van Hove 峰',
 'chapter': '31-square-lattice',
 'method': '完整二维 k 网格能带、等能线与保留全部态的归一化 DOS。',
 'reading': '左图颜色表示能量，不同等能线对应不同化学势；右图展示鞍点附近 DOS 峰，次近邻跃迁使峰偏离零能。',
 'limits': 'DOS 峰高依赖网格和分箱，有限图中不是数学无穷；加自旋只改变计数，不改变这个色散形状。',
 'order': 8}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t","data_stride");sizes([p["k_mesh"]],minimum=4)
    edges=grid(p["dos_edges"])
    if len(edges)<2 or np.any(np.diff(edges)<=0):raise ValueError("DOS edges must increase strictly")


def run(out,p):
    k=np.linspace(-np.pi,np.pi,p["k_mesh"],endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');t=p["t"]
    energy=M.square_band(kx,ky,t=t,tp=p["contour_tprime"])
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.7),layout='constrained')
    image=ax[0].pcolormesh(k,k,energy.T/t,shading='auto',cmap='RdBu_r',rasterized=True)
    levels=[v for v in p["contour_levels"] if energy.min()/t<v<energy.max()/t]
    if levels:
        cs=ax[0].contour(k,k,energy.T/t,levels=sorted(set(levels)),colors='black',linewidths=.8);ax[0].clabel(cs,fmt='%g',fontsize=9)
    ax[0].set(xlabel='kx a',ylabel='ky a',title='Square-lattice energy contours',aspect='equal');fig.colorbar(image,ax=ax[0],label='Energy / t',shrink=.8)
    rows=[];peaks=[];edges=grid(p["dos_edges"])
    energies=[M.square_band(kx,ky,t=t,tp=tp) for tp in p["tprime"]]
    if p["dos_auto_range"]:edges=np.linspace(min(edges[0],min(e.min() for e in energies)),max(edges[-1],max(e.max() for e in energies)),len(edges))
    for tp,e in zip(p["tprime"],energies):
        counts,bins=np.histogram(e,bins=edges)
        if counts.sum()!=e.size:raise ValueError("DOS edges exclude states; enable dos_auto_range or expand the range")
        hist=counts/(e.size*np.diff(bins));centers=(bins[:-1]+bins[1:])/2;peaks.append(hist.max())
        ax[1].plot(centers/t,hist*t,label=f't prime / t = {tp/t:g}');rows.extend([[tp,x,d] for x,d in zip(centers,hist)])
    ax[1].set(xlabel='Energy / t',ylabel='t x DOS per site',title='Density of states (normalized)');ax[1].legend()
    out.data('square_lattice_density_of_states',['tprime','energy_bin_center','density_of_states'],rows)
    small=k[::p["data_stride"]];xx,yy=np.meshgrid(small,small,indexing='ij')
    out.data('square_lattice_energy_grid',['kx','ky','energy'],zip(xx.ravel(),yy.ravel(),M.square_band(xx,yy,t=t,tp=p["contour_tprime"]).ravel()))
    out.figure('square_lattice_fermi_contours_density_of_states',fig)
    return dict(bandwidth=float(energy.max()-energy.min()),peak_dos=float(max(peaks)))
