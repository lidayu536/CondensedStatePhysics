"""Numerical two-sublattice spectra around one Dirac valley."""
import numpy as np
from simulations.common.output import plt
from simulations.common.configuration import grid
from simulations.studies import read_rows,finite_positive,require
from . import model as M

STUDY=dict(key='graphene_mass_study',chapter='32-honeycomb-graphene',section=3,
 title='子格质量如何把 Dirac 锥变成有隙能带',
 method='在 K 点附近逐动量构建 2×2 子格 Hamiltonian 并数值对角化；另扫质量并检验谷中心的直接带隙。',
 reading='上图叠加三个子格质量下的上下能带，灰虚线是无质量的线性 Dirac 近似；下图把 K 点直接带隙与质量逐一对应。',
 limits='采用最近邻等向跃迁，只显示一个谷附近的动量切线。子格质量产生能隙，但两谷贡献相抵，不能仅凭该图宣称 Chern 绝缘体。线性近似只在 |q a_CC| 很小时准确。',
 config='studies/illustrated.json',
 figure_notes={'graphene_mass_dirac_bands_and_gap.png':'点线由 2×2 子格矩阵数值对角化得到。质量从零增大时，K 点处上下带间距由零变成 2|M|；远离谷中心可看见真实晶格能带偏离线性锥。下图同时扫描正、负子格质量：普通能谱只能看到 |M|，不能决定拓扑符号。'})

def describe(p):return f't={p["t"]}, a_CC={p["bond_length"]}; M/t={p["masses_over_t"]}; q a_CC={p["q_values"]}; 方向={p["q_direction"]}; 质量扫描={p["mass_scan_over_t"]}'

def validate_config(p):
    finite_positive(p,'t','bond_length','dirac_validation_q','check_tolerance','slope_tolerance')
    direction=np.asarray(p['q_direction'],dtype=float)
    require(direction.shape==(2,) and np.isfinite(direction).all() and np.linalg.norm(direction)>0,'q_direction must be a nonzero finite 2-vector')
    for key in ('q_values','mass_scan_over_t'):
        values=grid(p[key]);require(len(values)>=3 and np.isfinite(values).all() and np.all(np.diff(values)>0),f'{key} must be a finite increasing grid')
    require(len(p['masses_over_t'])>=2 and np.isfinite(p['masses_over_t']).all(),'Use at least two finite masses')

def matrix_spectrum(k,mass,p):
    f=M.graphene_f(np.asarray(k)*p['bond_length'])
    h=np.zeros(f.shape+(2,2),complex);h[...,0,0]=mass;h[...,1,1]=-mass
    h[...,0,1]=-p['t']*f;h[...,1,0]=-p['t']*f.conjugate()
    return np.linalg.eigvalsh(h)

def run(out,p):
    q=grid(p['q_values']);direction=np.asarray(p['q_direction'],float);direction/=np.linalg.norm(direction)
    k=(M.KPOINT+q[:,None]*direction)/p['bond_length'];rows=[];gaprows=[]
    fig,ax=plt.subplots(2,1,figsize=(8,8.5),layout='constrained')
    for ratio in p['masses_over_t']:
        e=matrix_spectrum(k,ratio*p['t'],p)/p['t']
        line,=ax[0].plot(q,e[:,1],label=f'M/t = {ratio:g}')
        ax[0].plot(q,e[:,0],color=line.get_color())
        rows.extend([float(ratio),float(x),float(a),float(b),float(1.5*abs(x))] for x,(a,b) in zip(q,e))
    ax[0].plot(q,1.5*abs(q),'--',color='0.5',lw=1,label='Massless linear Dirac approximation')
    ax[0].plot(q,-1.5*abs(q),'--',color='0.5',lw=1)
    massgrid=grid(p['mass_scan_over_t'])
    for ratio in massgrid:
        e=matrix_spectrum(M.KPOINT/p['bond_length'],ratio*p['t'],p)
        gaprows.append([float(ratio),float((e[1]-e[0])/p['t']),float(2*abs(ratio))])
    ax[1].plot(massgrid,2*abs(massgrid),label='Direct gap 2|M| / t')
    ax[1].plot(massgrid,[r[1] for r in gaprows],'o',ms=3,markevery=max(1,len(massgrid)//17),label='Numerical matrix spectrum')
    ax[0].set(xlabel=r'Momentum offset $q a_{CC}$',ylabel='Energy / t',title='A mass opens the Dirac cone')
    ax[1].set(xlabel='Sublattice mass M / t',ylabel='Valley direct gap / t',title='Spectral gap loses the sign of the mass')
    for a in ax:a.axhline(0,color='0.7',lw=.6)
    ax[0].legend(fontsize=11,loc='upper center',bbox_to_anchor=(.5,-.18),ncol=2)
    ax[1].legend(fontsize=11)
    out.data('graphene_mass_dirac_band_cuts',['mass_over_t','q_bond_length','lower_energy_over_t','upper_energy_over_t','massless_dirac_positive_over_t'],rows)
    out.data('graphene_mass_valley_direct_gap',['mass_over_t','numeric_gap_over_t','exact_gap_over_t'],gaprows)
    out.figure('graphene_mass_dirac_bands_and_gap',fig)
    return dict(band_points=len(rows),gap_points=len(gaprows),valleys_shown=1)

def validate(directory,p):
    direction=np.asarray(p['q_direction'],float);direction/=np.linalg.norm(direction)
    maxerror=0.
    for r in read_rows(directory,'graphene_mass_dirac_band_cuts'):
        q=float(r['q_bond_length']);mass=float(r['mass_over_t'])*p['t']
        k=(M.KPOINT+q*direction)/p['bond_length']
        reference=float(M.energy(k,p['t'],mass,p['bond_length'],[1.,1.,1.]))/p['t']
        maxerror=max(maxerror,abs(float(r['upper_energy_over_t'])-reference),abs(float(r['lower_energy_over_t'])+reference))
    gaperror=max(abs(float(r['numeric_gap_over_t'])-2*abs(float(r['mass_over_t']))) for r in read_rows(directory,'graphene_mass_valley_direct_gap'))
    q=p['dirac_validation_q'];slope=float(M.energy((M.KPOINT+q*direction)/p['bond_length'],p['t'],0.,p['bond_length'],[1.,1.,1.]))/(p['t']*q)
    require(maxerror<p['check_tolerance'] and gaperror<p['check_tolerance'],'Matrix spectrum does not match the independent structure-factor expression')
    require(abs(slope-1.5)<p['slope_tolerance'],'Three-bond Dirac slope must approach 3/2')
    return dict(passed=True,structure_factor_energy_error=maxerror,exact_valley_gap_error=gaperror,small_q_slope=slope,exact_small_q_slope=1.5)
