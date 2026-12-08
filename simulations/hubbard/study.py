"""Full fixed-N dimer ED, including all three Sz sectors."""
import numpy as np
from scipy.linalg import block_diag
from simulations.common.output import plt
from simulations.common.configuration import grid
from simulations.studies import read_rows,finite_positive,require
from . import model as M

STUDY=dict(key='hubbard_dimer_study',chapter='30-hubbard-chain',section=1,
 title='从自由跃迁到超交换：二聚体的交换劈裂与双占据',
 method='在全部 N=2 的六个 Fock 态中逐 U 建矩阵并对角化，跨三个 Sz 扇区；与精确二聚体和 Hellmann—Feynman 公式比较。',
 reading='上图比较精确劈裂、六维数值谱与大 U 的 4t²/U 近似，下图展示相互作用抑制真实双占据。',
 limits='仅为两个格点的半填充精确问题，不能据此直接决定无限链的 Mott 临界行为。双占据是两点总和，除以二才是每点值。',
 config='studies/illustrated.json',
 figure_notes={'hubbard_dimer_exchange_double_occupancy.png':'数值点来自完整固定粒子数 Fock 扇区；实线来自独立两态块公式。虚线只在图中标明的大 U 区间使用；U 不够大时，4t²/U 可明显高估交换劈裂。下图总双占据从 U=0 的 1/2 逐渐减小。'})

def describe(p):return f'L={p["sites"]}, N={p["particles"]}; 开放二聚体; t={p["t"]}; U/t 网格={p["u_over_t"]}'
def validate_config(p):
    finite_positive(p,'t','strong_coupling_min','check_tolerance','finite_difference_tolerance')
    require(p['sites']==p['particles']==2,'This exact dimer protocol is defined for L=N=2')
    xs=grid(p['u_over_t'])
    require(np.isfinite(xs).all() and all(u>=0 for u in xs),'Use finite repulsive U>=0')
    require(len(xs)>=3 and np.all(np.diff(xs)>0),'Use at least three strictly increasing interaction points')

def run(out,p):
    xs=grid(p['u_over_t']);rows=[];exchange=[];doubles=[]
    for x in xs:
        U=x*p['t'];blocks=[];basis=[]
        for nup in range(p['particles']+1):
            ndown=p['particles']-nup
            if nup<=p['sites'] and ndown<=p['sites']:
                h,b=M.hubbard(p['sites'],U,nup,ndown,t=p['t'],periodic=False)
                blocks.append(h.toarray());basis.extend(b)
        H=block_diag(*blocks);e,v=np.linalg.eigh(H);mask=(1<<p['sites'])-1
        double=np.array([((b&mask)&(b>>p['sites'])).bit_count() for b in basis])
        occupancy=float(np.dot(abs(v[:,0])**2,double))
        triplet_energy=float(np.linalg.eigvalsh(blocks[0])[0])
        split=float(triplet_energy-e[0]);exchange.append(split/p['t']);doubles.append(occupancy)
        rows.append([x,float(U),float(e[0]),split,occupancy,len(basis)])
    fig,ax=plt.subplots(2,1,figsize=(8,8.5),layout='constrained')
    exact=(np.sqrt(xs*xs+16)-xs)/2;strong=xs>=p['strong_coupling_min']
    ax[0].plot(xs,exact,label='Exact two-state result')
    ax[0].plot(xs,exchange,'o',ms=3,markevery=max(1,len(xs)//16),label='Full fixed-N Fock ED')
    ax[0].plot(xs[strong],4/xs[strong],'--',label='4t^2/U (large U)')
    exact_double=(1-xs/np.sqrt(xs*xs+16))/2
    ax[1].plot(xs,exact_double,label='Exact energy derivative')
    ax[1].plot(xs,doubles,'o',ms=3,markevery=max(1,len(xs)//16),label='ED expectation')
    ax[0].set(xlabel='Repulsion U / t',ylabel='Singlet-triplet splitting / t',title='Exchange beyond the large-U limit')
    ax[1].set(xlabel='Repulsion U / t',ylabel='Total double occupancy (two sites)',title='Real double occupancy is suppressed')
    for a in ax:a.legend(fontsize=11)
    out.data('hubbard_dimer_interaction_exchange_occupancy',['U_over_t','U','ground_energy','exchange_splitting','total_double_occupancy','sector_dimension'],rows)
    out.figure('hubbard_dimer_exchange_double_occupancy',fig)
    return dict(points=len(rows),fixed_particle_dimension=len(basis),minimum_interaction_occupancy=float(doubles[np.argmin(xs)]))

def validate(directory,p):
    rows=read_rows(directory,'hubbard_dimer_interaction_exchange_occupancy');energy_error=occupancy_error=exchange_error=0.
    U=np.array([float(r['U']) for r in rows]);E=np.array([float(r['ground_energy']) for r in rows]);D=np.array([float(r['total_double_occupancy']) for r in rows])
    for r,u,d,e in zip(rows,U,D,E):
        root=np.sqrt(u*u+16*p['t']**2)
        energy_error=max(energy_error,abs(e-(u-root)/2))
        exchange_error=max(exchange_error,abs(float(r['exchange_splitting'])-(root-u)/2))
        occupancy_error=max(occupancy_error,abs(d-(1-u/root)/2))
        require(int(r['sector_dimension'])==6,'All N=2 Fock states must be retained')
    require(max(energy_error,exchange_error)<p['check_tolerance']*p['t'] and occupancy_error<p['check_tolerance'],'Exact dimer comparison failed')
    # A numerical derivative is an additional independent observable check.
    derivative=np.gradient(E,U,edge_order=2);interior_error=float(np.max(abs(derivative[1:-1]-D[1:-1])))
    require(interior_error<p['finite_difference_tolerance'],'Energy derivative / occupancy mismatch; refine U grid')
    return dict(passed=True,exact_ground_energy_error=float(energy_error),exact_exchange_splitting_error=float(exchange_error),exact_double_occupancy_error=float(occupancy_error),finite_difference_hellmann_feynman_error=interior_error,fock_dimension=6)
