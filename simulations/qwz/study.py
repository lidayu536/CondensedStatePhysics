"""Mass scans, FHS mesh checks and Berry-curvature maps for the QWZ model."""
import numpy as np
from simulations.common.output import plt
from simulations.common.configuration import grid
from simulations.studies import read_rows,finite_positive,require
from . import model as M

STUDY=dict(key='qwz_mass_grid_study',chapter='35-chern-models',section=2,
 title='QWZ 质量扫描、网格检查与正负 Chern 曲率地图',
 method='对每个质量和周期动量网格构建下能带本征态，用 FHS 链变量求 Chern 数与每个网格小方格的 Berry 通量；用连续解析曲率积分和随机规范变换独立检查。',
 reading='相图在 m/t=-2,0,2 的闭隙点中断；三种网格检验离散化稳定性。两幅热图分别显示 C=+1 与 C=-1 的局部曲率分布及积分符号。',
 limits='闭隙点没有分离的下能带，Chern 数不定义。FHS 整数稳定本身不是任意粗网格都可信的证明；靠近转变应增加网格，并与连续曲率或边界谱交叉检查。热图数值是小方格通量除以面积。',
 config='studies/illustrated.json',
 figure_notes={
 'qwz_mass_chern_mesh_convergence.png':'质量由负扫到正时，Chern 数依次为 0、+1、-1、0。本教程下能带符号遵循已有模型约定。三种网格用不同点型叠加；在 m/t=-2、0、2 留空，并以虚线标出闭隙位置。',
 'qwz_berry_curvature_opposite_masses.png':'每个像素来自规范不变的四边形链变量通量，再除以 Δk²。m/t=-1 的曲率积分给 C=+1，m/t=+1 给 C=-1。两图共用对称色标，因此颜色强度可以直接比较；局部曲率有空间结构，Chern 数是其全 Brillouin 区积分。'})

def describe(p):return f't={p["t"]}; m/t={p["mass_over_t"]}; FHS 网格={p["grids"]}; 曲率质量={p["curvature_masses_over_t"]}, N={p["curvature_grid"]}; 连续积分 N={p["validation_grid"]}; 规范种子={p["gauge_seed"]}'

def validate_config(p):
    finite_positive(p,'t','gap_tolerance','check_tolerance','analytic_integral_tolerance')
    require(len(p['grids'])>=2 and all(isinstance(n,int) and not isinstance(n,bool) and 7<=n<=301 for n in p['grids']),'Use at least two integer FHS grids in [7,301]')
    for key in ('curvature_grid','validation_grid'):
        require(isinstance(p[key],int) and not isinstance(p[key],bool) and 7<=p[key]<=501,f'{key} must be an integer in [7,501]')
    masses=grid(p['mass_over_t']);require(len(masses)>=4 and np.isfinite(masses).all() and np.all(np.diff(masses)>0),'Use a finite increasing mass grid')
    require(len(p['curvature_masses_over_t'])>=2 and np.isfinite(p['curvature_masses_over_t']).all(),'Use at least two finite curvature masses')
    require(all(min(abs(x-c) for c in (-2,0,2))*p['t']>=p['gap_tolerance'] for x in p['curvature_masses_over_t']),'Curvature heatmaps require open band gaps')
    require(isinstance(p['gauge_seed'],int) and not isinstance(p['gauge_seed'],bool) and p['gauge_seed']>=0,'gauge_seed must be a nonnegative integer')

def gap(p,x):return 2*p['t']*min(abs(x-c) for c in (-2,0,2))
def expected(x):return 0 if x<-2 or x>2 else (1 if x<0 else -1)

def curvature(p,x,n):
    k=np.linspace(-np.pi,np.pi,n,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij')
    d=M.qwz_d(kx,ky,x*p['t'],t=p['t']);states=M.lower_states(d);chern,flux=M.chern_states(states)
    return k,states,chern,flux

def analytic_curvature(kx,ky,mass,p):
    t=p['t'];d=M.qwz_d(kx,ky,mass,t=t)
    dx=np.stack(np.broadcast_arrays(t*np.cos(kx),np.zeros_like(kx),-t*np.sin(kx)),axis=-1)
    dy=np.stack(np.broadcast_arrays(np.zeros_like(ky),t*np.cos(ky),-t*np.sin(ky)),axis=-1)
    return np.sum(d*np.cross(dx,dy),axis=-1)/(2*np.linalg.norm(d,axis=-1)**3)

def run(out,p):
    masses=grid(p['mass_over_t']);rows=[]
    fig,ax=plt.subplots(figsize=(8,4.7),layout='constrained')
    for index,n in enumerate(p['grids']):
        values=[]
        for x in masses:
            opened=gap(p,x)/2>=p['gap_tolerance']
            c=M.qwz_chern(x*p['t'],N=n,t=p['t'],gap_tolerance=p['gap_tolerance']) if opened else None
            rows.append([float(x),n,float(c) if opened else '',gap(p,x),int(opened)])
            values.append(c if opened else np.nan)
        ax.plot(masses,values,marker=['o','s','x'][index%3],ms=4,alpha=.75,label=f'FHS {n} x {n}')
    for x in (-2,0,2):ax.axvline(x,color='0.65',ls='--',lw=1)
    ax.set(xlabel='Mass m / t',ylabel='Lower-band Chern number',ylim=(-1.35,1.35),yticks=[-1,0,1],title='Mass-driven transitions: exclude the closing gaps')
    ax.legend(fontsize=11,loc='upper right')
    out.data('qwz_mass_chern_grid_scan',['mass_over_t','grid','chern','bulk_gap','gapped'],rows)
    out.figure('qwz_mass_chern_mesh_convergence',fig)
    n=p['curvature_grid'];dk=2*np.pi/n;maps=[];maprows=[]
    for x in p['curvature_masses_over_t']:
        k,u,c,flux=curvature(p,x,n);centers=k+dk/2;omega=flux/dk**2;maps.append((x,c,omega))
        for i,kx in enumerate(centers):
            for j,ky in enumerate(centers):maprows.append([x,float(kx),float(ky),float(flux[i,j]),float(omega[i,j]),float(analytic_curvature(np.asarray(kx),np.asarray(ky),x*p['t'],p))])
    fig,axes=plt.subplots(len(maps),1,figsize=(8,5.2*len(maps)),layout='constrained',squeeze=False)
    limit=max(float(np.max(abs(omega))) for _,_,omega in maps)
    for ax,(x,c,omega) in zip(axes[:,0],maps):
        im=ax.imshow(omega.T,origin='lower',extent=(-np.pi,np.pi,-np.pi,np.pi),vmin=-limit,vmax=limit,cmap='RdBu_r',interpolation='nearest',aspect='equal')
        ax.set(xlabel=r'$k_x$',ylabel=r'$k_y$',title=f'm/t = {x:g}, C = {c:+.0f}',xticks=[-np.pi,0,np.pi],yticks=[-np.pi,0,np.pi],xticklabels=['-pi','0','pi'],yticklabels=['-pi','0','pi'])
    fig.colorbar(im,ax=axes[:,0].tolist(),label=r'Cell-averaged Berry curvature $\Omega_{xy}$',shrink=.85)
    out.data('qwz_berry_curvature_cell_flux',['mass_over_t','kx_cell_center','ky_cell_center','fhs_flux','fhs_cell_average_curvature','analytic_center_curvature'],maprows)
    out.figure('qwz_berry_curvature_opposite_masses',fig)
    return dict(chern_points=len(rows),curvature_cells=len(maprows),heatmaps=len(maps),minimum_nonzero_scanned_gap=min(r[3] for r in rows if r[4]))

def validate(directory,p):
    rows=read_rows(directory,'qwz_mass_chern_grid_scan');maxerror=0.;excluded=0
    for r in rows:
        x=float(r['mass_over_t'])
        if int(r['gapped']):maxerror=max(maxerror,abs(float(r['chern'])-expected(x)))
        else:require(r['chern']=='','A closing gap must not be assigned a Chern number');excluded+=1
    require(maxerror<p['check_tolerance'],'FHS mass phases disagree with the four-Dirac-mass phase diagram')
    n=p['validation_grid'];k=np.linspace(-np.pi,np.pi,n,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');integrals={};gaugeerror=0.
    rng=np.random.default_rng(p['gauge_seed'])
    for x in p['curvature_masses_over_t']:
        integral=float(np.mean(analytic_curvature(kx,ky,x*p['t'],p))*2*np.pi)
        require(abs(integral-expected(x))<p['analytic_integral_tolerance'],'Independent continuous Berry-curvature integral failed; refine validation_grid')
        integrals[str(x)]=integral
        _,u,c,flux=curvature(p,x,p['curvature_grid']);phase=np.exp(1j*rng.uniform(0,2*np.pi,u.shape[:-1]));newc,newflux=M.chern_states(u*phase[...,None])
        gaugeerror=max(gaugeerror,abs(newc-c),float(np.max(abs(newflux-flux))))
    require(gaugeerror<p['check_tolerance'],'FHS flux changed under independent random local phases')
    # The CSV sum checks the displayed heatmaps, independent of fresh eigenvectors.
    for x in p['curvature_masses_over_t']:
        total=sum(float(r['fhs_flux']) for r in read_rows(directory,'qwz_berry_curvature_cell_flux') if float(r['mass_over_t'])==x)/(2*np.pi)
        require(abs(total-expected(x))<p['check_tolerance'],'Archived heatmap flux does not integrate to its Chern number')
    return dict(passed=True,phase_diagram_error=float(maxerror),excluded_gap_closings=excluded,continuous_curvature_integrals=integrals,random_phase_flux_error=float(gaugeerror))
