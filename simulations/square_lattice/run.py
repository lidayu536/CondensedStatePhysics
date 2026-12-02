"""Run and plot square_lattice; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'square_lattice',
 'title': '二维方格：费米面与 van Hove 峰',
 'chapter': '31-square-lattice',
 'method': '均匀二维 k 网格能带、等能线与归一化直方图态密度。',
 'parameters': 't=1；k 网格 512×512；每胞一个无自旋轨道；比较 t′=0 与 0.3；DOS 分箱宽约 0.04。',
 'reading': '左图颜色表示能量，不同等能线对应不同化学势；右图展示鞍点附近 DOS 峰，次近邻跃迁使峰偏离零能。',
 'limits': 'DOS 峰高依赖网格和分箱，有限图中不是数学无穷；加自旋只改变计数，不改变这个色散形状。',
 'order': 8}

def run(out):
    k=np.linspace(-np.pi,np.pi,512,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');energy=M.square_band(kx,ky)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.7),layout='constrained')
    image=ax[0].pcolormesh(k,k,energy.T,shading='auto',cmap='RdBu_r',rasterized=True)
    cs=ax[0].contour(k,k,energy.T,levels=[-3,-1,0,1,3],colors='black',linewidths=.8);ax[0].clabel(cs,fmt='%g',fontsize=9)
    ax[0].set(xlabel='kx a',ylabel='ky a',title='Square-lattice energy contours',aspect='equal');fig.colorbar(image,ax=ax[0],label='Energy / t',shrink=.8)
    rows=[]
    edges=np.linspace(-5.3,4.1,236)
    for tp in (0.,.3):
        e=M.square_band(kx,ky,tp=tp);hist,bins=np.histogram(e,bins=edges,density=True);centers=(bins[:-1]+bins[1:])/2
        ax[1].plot(centers,hist,label=f't prime / t = {tp:g}');rows.extend([[tp,x,d] for x,d in zip(centers,hist)])
        assert abs(np.sum(hist*np.diff(bins))-1)<1e-12
    ax[1].set(xlabel='Energy / t',ylabel='DOS per site (spinless)',title='Density of states (binned)');ax[1].legend()
    out.data('square_lattice_density_of_states',['tprime','energy_bin_center','density_of_states'],rows)
    small=k[::8];xx,yy=np.meshgrid(small,small,indexing='ij');out.data('square_lattice_energy_grid',['kx','ky','energy'],zip(xx.ravel(),yy.ravel(),M.square_band(xx,yy).ravel()))
    out.figure('square_lattice_fermi_contours_density_of_states',fig)
