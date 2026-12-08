"""Finite SSH edge overlap and normalized two-state density."""
import numpy as np
from simulations.common.output import plt
from simulations.studies import read_rows,finite_positive,require
from . import model as M

STUDY=dict(key='ssh_size_study',chapter='28-ssh-boundaries',section=2,
 title='把两种长度放在同一张图上：端态劈裂与空间包络',
 method='对开放 SSH 实空间矩阵逐尺寸对角化；选取两条最靠近零的态并平均密度。',
 reading='上图改变链长和键比，下图固定链长比较数值子空间密度与半无限链几何包络。',
 limits='有限链劈裂与无限体带隙不同；空间密度平均两态以避免近简并本征基的任意性。斜率近似只在链远长于局域长度时成立。',
 config='studies/illustrated.json',
 figure_notes={'ssh_chain_length_edge_splitting_density.png':'上图的每个点来自独立有限矩阵谱，同色虚线仅表示 rᴺ 的预期斜率并以最长可分辨链数值定标，不是额外拟合。低于配置中 resolution_floor 的能级不连入指数趋势，而在下限处用倒三角表示；CSV 仍保存原值与标记。下图平均两端态的密度；两端有峰，而两条态可以各自同时占据两个端点。'})

def describe(p):return f't₂={p["t2"]}; t₁/t₂={p["ratios"]}; N={p["cells"]}; 密度图 N={p["density_cells"]}, r={p["density_ratio"]}; 最低可分辨 |E|/t₂={p["resolution_floor"]}'
def validate_config(p):
    finite_positive(p,'t2','resolution_floor','check_tolerance')
    require(all(isinstance(n,int) and 2<=n<=128 for n in [*p['cells'],p['density_cells']]),'Cells must be integers in [2,128]')
    require(len(p['cells'])>=2 and len(set(p['cells']))==len(p['cells']),'Use distinct chain lengths')
    require(len(p['ratios'])>=1,'Use at least one hopping ratio')
    require(all(0<r<1 for r in [*p['ratios'],p['density_ratio']]),'This localized-edge study requires 0<r<1')
    require(p['density_states']==2,'Use the complete two-edge-state subspace')

def run(out,p):
    rows=[];fig,ax=plt.subplots(2,1,figsize=(8,8.5),layout='constrained')
    sizes=sorted(p['cells'])
    for r in p['ratios']:
        minimum=[]
        for n in sizes:
            e=np.linalg.eigvalsh(M.ssh(n,r*p['t2'],p['t2']))
            low=float(np.min(abs(e)));minimum.append(low/p['t2'])
            rows.append([r,n,low,2*low,low>p['resolution_floor']*p['t2']])
        minimum=np.asarray(minimum);resolved=minimum>p['resolution_floor']
        line,=ax[0].semilogy(sizes,np.where(resolved,minimum,np.nan),'o-',label=f'r={r:g}')
        if np.any(~resolved):ax[0].scatter(np.asarray(sizes)[~resolved],np.full(np.sum(~resolved),p['resolution_floor']),marker='v',color=line.get_color())
        if np.any(resolved):
            anchor=np.flatnonzero(resolved)[-1];reference=minimum[anchor]*r**(np.asarray(sizes)-sizes[anchor])
            ax[0].semilogy(sizes,np.where(reference>p['resolution_floor'],reference,np.nan),'--',alpha=.6,color=line.get_color())
    ax[0].axhline(p['resolution_floor'],color='0.6',lw=.8,ls=':',label=f'Resolution floor {p["resolution_floor"]:g}')
    n=p['density_cells'];r=p['density_ratio']
    e,v=np.linalg.eigh(M.ssh(n,r*p['t2'],p['t2']))
    chosen=np.argsort(abs(e))[:p['density_states']]
    density=(abs(v[:,chosen])**2).mean(axis=1)
    analytic=np.zeros(2*n)
    weights=(1-r*r)/(1-r**(2*n))*r**(2*np.arange(n))
    analytic[::2]=weights/2;analytic[1::2]=weights[::-1]/2
    x=np.arange(1,2*n+1)
    ax[1].plot(x,density,'o',ms=4,label='ED two-state mean')
    ax[1].plot(x,analytic,'-',alpha=.8,label='Geometric edge envelope')
    ax[0].set(xlabel='Number of unit cells N',ylabel='min |E| / t2',title='Finite edge overlap')
    ax[1].set(xlabel='Orbital index (A1, B1, ..., AN, BN)',ylabel='Normalized density',title=f'Edge subspace: N={n}, r={r:g}')
    for a in ax:a.legend(fontsize=11)
    out.data('ssh_chain_length_edge_splitting',['t1_over_t2','cells','min_abs_energy','two_state_splitting','above_resolution_floor'],rows)
    out.data('ssh_edge_density_geometric_comparison',['orbital','ed_subspace_density','geometric_reference'],zip(x,density,analytic))
    out.figure('ssh_chain_length_edge_splitting_density',fig)
    return dict(points=len(rows),density_normalization=float(density.sum()),smallest_energy=float(min(row[2] for row in rows)),unresolved_points=sum(not row[4] for row in rows))

def validate(directory,p):
    errors=[]
    for row in read_rows(directory,'ssh_chain_length_edge_splitting'):
        n=int(row['cells']);r=float(row['t1_over_t2'])
        # Independent bipartite singular values reproduce |E| without diagonalizing H.
        q=np.diag(np.full(n,r*p['t2']))+np.diag(np.full(n-1,p['t2']),-1)
        expected=np.linalg.svd(q,compute_uv=False)[-1]
        errors.append(abs(float(row['min_abs_energy'])-expected))
    density=read_rows(directory,'ssh_edge_density_geometric_comparison')
    norm=sum(float(r['ed_subspace_density']) for r in density)
    envelope=max(abs(float(r['ed_subspace_density'])-float(r['geometric_reference'])) for r in density)
    require(max(errors)<p['check_tolerance']*p['t2'],'SSH singular-value spectrum mismatch')
    require(abs(norm-1)<p['check_tolerance'],'SSH density not normalized')
    return dict(passed=True,singular_value_energy_error=float(max(errors)),density_normalization_error=abs(norm-1),finite_vs_geometric_density_error=envelope)
