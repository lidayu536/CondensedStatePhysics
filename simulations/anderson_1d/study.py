"""Disorder dependence with independent realizations and common random numbers."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from simulations.common.output import plt
from simulations.studies import read_rows,finite_positive,require
from . import model as M

STUDY=dict(key='anderson_disorder_study',chapter='19-disorder',section=3,
 title='从一条波函数到统计趋势：无序、尺寸与 IPR',
 method='开放三对角 Hamiltonian 的带中心相邻能级本征态；每个尺寸独立无序样本，跨 W 使用同一基础随机构型。',
 reading='均值和标准误随无序变化；下图显示同一随机构型在不同 W 下的一个带中心态。',
 limits='有限尺寸和有限无序样本不用于证明热力学标度或精确提取局域长度。下图是单个样本，不能代表平均密度；误差条仅表示样本均值的标准误。',
 config='studies/illustrated.json',
 figure_notes={'anderson_disorder_ipr_size_wavefunctions.png':'上图以误差条显示样本平均 IPR，W=0 的参照为开放链精确 3/[2(L+1)]；更大 IPR 表示更少格点参与。下图保持基础无序图案不变，只放大无序强度；不同曲线仍可能对应不同的中心能量本征态。为使对数图可读，低于图例所列 plot_density_floor 的概率在显示时截到该下限，CSV 保存未截断的原值；下限处的平台不是物理尾部。'})

def describe(p):return f't={p["t"]}; L={p["sizes"]}; W/t={p["disorder_over_t"]}; 每点 {p["samples"]} 个样本; seed={p["seed"]}; 对数图显示下限={p["plot_density_floor"]}'
def validate_config(p):
    finite_positive(p,'t','plot_density_floor','check_tolerance')
    require(p['plot_density_floor']<1,'plot_density_floor must lie below 1')
    require(len(p['sizes'])>=1 and len(p['profile_disorder_over_t'])>=1,'Use nonempty size and profile lists')
    require(all(isinstance(n,int) and n%2==0 and 4<=n<=512 for n in [*p['sizes'],p['profile_size']]),'Use even open-chain sizes in [4,512]')
    require(isinstance(p['samples'],int) and 2<=p['samples']<=1000,'samples must be in [2,1000]')
    require(isinstance(p['seed'],int) and p['seed']>=0,'Nonnegative integer seed required')
    require(isinstance(p['profile_sample'],int) and p['profile_sample']>=0,'profile_sample must be nonnegative')
    require(all(np.isfinite(w) and w>=0 for w in [*p['disorder_over_t'],*p['profile_disorder_over_t']]),'Disorder must be finite and nonnegative')
    require(0 in p['disorder_over_t'],'Include the exact W=0 reference')

def state(p,L,w,sample):
    rng=np.random.default_rng(np.random.SeedSequence([p['seed'],L,sample]))
    diagonal,off=M.hamiltonian_diagonals(L,w*p['t'],rng,t=p['t'])
    e,v=eigh_tridiagonal(diagonal,off,select='i',select_range=(L//2,L//2))
    return float(e[0]),v[:,0]

def run(out,p):
    raw=[];summary=[];fig,ax=plt.subplots(2,1,figsize=(8,8.5),layout='constrained')
    for L in p['sizes']:
        means=[];sems=[]
        for w in p['disorder_over_t']:
            values=[]
            for sample in range(p['samples']):
                e,v=state(p,L,w,sample);ipr=float(M.inverse_participation_ratio(v[:,None])[0]);values.append(ipr)
                raw.append([L,w,sample,e,ipr,float(np.sum(abs(v)**2))])
            mean=float(np.mean(values));sem=float(np.std(values,ddof=1)/np.sqrt(len(values)))
            means.append(mean);sems.append(sem);summary.append([L,w,mean,sem,len(values)])
        ax[0].errorbar(p['disorder_over_t'],means,yerr=sems,marker='o',capsize=3,label=f'L={L}')
        ax[0].scatter([0],[3/(2*(L+1))],marker='x',color='black',s=40)
    profiles=[];L=p['profile_size']
    for w in p['profile_disorder_over_t']:
        e,v=state(p,L,w,p['profile_sample']);prob=abs(v)**2
        ax[1].semilogy(np.arange(1,L+1),np.maximum(prob,p['plot_density_floor']),label=f'W/t={w:g}')
        profiles.extend([w,j+1,e,float(vv)] for j,vv in enumerate(prob))
    ax[0].set(xlabel='Disorder width W / t',ylabel='Mean IPR (standard error)',title='Band-centre eigenstates')
    ax[1].set(xlabel='Site index',ylabel='Probability (log scale)',title=f'One fixed disorder pattern, L={L}')
    ax[1].axhline(p['plot_density_floor'],color='0.6',lw=.8,ls=':',label=f'Display floor {p["plot_density_floor"]:g}')
    ax[1].set_ylim(bottom=p['plot_density_floor']/2)
    for a in ax:a.legend(fontsize=11)
    out.data('anderson_disorder_independent_realizations',['sites','W_over_t','sample','energy','ipr','norm'],raw)
    out.data('anderson_disorder_ipr_mean_standard_error',['sites','W_over_t','mean_ipr','standard_error','samples'],summary)
    out.data('anderson_disorder_selected_state_density',['W_over_t','site','energy','probability'],profiles)
    out.figure('anderson_disorder_ipr_size_wavefunctions',fig)
    return dict(realizations=len(raw),summary_points=len(summary),seed=p['seed'])

def validate(directory,p):
    rows=read_rows(directory,'anderson_disorder_independent_realizations')
    clean_error=0.;norm_error=0.
    for r in rows:
        L=int(r['sites']);ipr=float(r['ipr'])
        require(1/L-p['check_tolerance']<=ipr<=1+p['check_tolerance'],'IPR outside exact normalized-state bounds')
        norm_error=max(norm_error,abs(float(r['norm'])-1))
        if float(r['W_over_t'])==0:clean_error=max(clean_error,abs(ipr-3/(2*(L+1))))
    require(clean_error<p['check_tolerance'] and norm_error<p['check_tolerance'],'Clean open-chain reference or normalization failed')
    summaries=read_rows(directory,'anderson_disorder_ipr_mean_standard_error')
    error=0.
    for r in summaries:
        values=[float(v['ipr']) for v in rows if v['sites']==r['sites'] and v['W_over_t']==r['W_over_t']]
        error=max(error,abs(np.mean(values)-float(r['mean_ipr'])),abs(np.std(values,ddof=1)/np.sqrt(len(values))-float(r['standard_error'])))
    require(error<p['check_tolerance'],'Saved sample aggregation mismatch')
    return dict(passed=True,clean_open_chain_ipr_error=float(clean_error),normalization_error=float(norm_error),saved_mean_and_error_error=float(error),independent_samples_per_point=p['samples'])
