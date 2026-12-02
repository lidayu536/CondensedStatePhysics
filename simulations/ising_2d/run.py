"""Run and plot ising_2d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M
from matplotlib.colors import ListedColormap
from simulations.common.statistics import blocked_estimate, tau_int

CASE = {'key': 'ising_2d_mc',
 'title': '二维 Ising：真正运行 Monte Carlo',
 'chapter': '33-ising-monte-carlo',
 'method': '棋盘 Metropolis，支持开放或偶数周期格子；独立链、分块与自相关检查。',
 'reading': '磁化绝对值在临界区随尺寸平滑变化，比热出现有限峰；构型图展示低温磁畴、中间临界纹理与高温无序。',
 'limits': '有限网格无真正非解析相变；误差条是有限采样估计，临界慢化可能使其偏小，不能用两种尺寸和短链精确拟合 Tc 或临界指数。',
 'order': 10}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J","chains","sweeps","thin","block_size","reference_points","max_lag","variance_floor")
    positive(p,"burn","seed",zero=True);sizes(p["sizes"],minimum=3 if p["periodic"] else 2,even=p["periodic"])
    if min(p["temperatures"]+p["snapshot_temperatures"])<=0:raise ValueError("Temperatures must be positive")
    records=(p["sweeps"]+p["thin"]-1)//p["thin"]
    if records%p["block_size"] or records*p["chains"]//p["block_size"]<2:raise ValueError("Saved records must divide into at least two complete jackknife blocks")
    if p["initial"] not in ("random","up","down"):raise ValueError("Invalid initial state")
    if p["snapshot_size"] is not None and p["snapshot_size"] not in p["sizes"]:raise ValueError("snapshot_size must be in sizes")
    if not 0<p["window_fraction"]<=1:raise ValueError("window_fraction must lie in (0,1]")


def run(out,p):
    J=p["J"];tc=2*J/np.log(1+np.sqrt(2));temps=np.array(p["temperatures"])
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];samples=[];snapshots={}
    snapshot_size=p["snapshot_size"] if p["snapshot_size"] is not None else max(p["sizes"])
    snapshot_indices={int(np.argmin(abs(temps-t))) for t in p["snapshot_temperatures"]}
    for L in p["sizes"]:
        mags=[];magerrs=[];heats=[];heaterrs=[]
        for ti,T in enumerate(temps):
            chains=[]
            for repeat in range(p["chains"]):
                seed=int(np.random.SeedSequence([p["seed"],L,ti,repeat]).generate_state(1)[0])
                records,spins=M.ising_metropolis(L,float(T),seed,burn=p["burn"],sweeps=p["sweeps"],thin=p["thin"],J=J,h=p["h"],periodic=p["periodic"],initial=p["initial"])
                chains.append(records);samples.extend([[L,T,repeat,seed,i,e,m] for i,(e,m) in enumerate(records)])
                if L==snapshot_size and repeat==0 and ti in snapshot_indices:snapshots[float(T)]=spins.copy()
            chains=np.array(chains)
            mag,magerr=blocked_estimate(chains,lambda x:np.mean(abs(x[:,1])),block=p["block_size"])
            heat,heaterr=blocked_estimate(chains,lambda x:L*L*np.var(x[:,0])/T**2,block=p["block_size"])
            energy,energyerr=blocked_estimate(chains,lambda x:np.mean(x[:,0]),block=p["block_size"])
            second=np.mean(chains[:,:,1]**2);binder=1-np.mean(chains[:,:,1]**4)/(3*second**2) if second>0 else ''
            tau=max(tau_int(abs(c[:,1]),max_lag=p["max_lag"],window_fraction=p["window_fraction"],variance_floor=p["variance_floor"]) for c in chains)
            rows.append([L,T,mag,magerr,heat,heaterr,energy,energyerr,binder,tau])
            mags.append(mag);magerrs.append(magerr);heats.append(heat);heaterrs.append(heaterr)
        ax[0].errorbar(temps/J,mags,yerr=magerrs,marker='o',capsize=3,label=f'MC L={L}')
        ax[1].errorbar(temps/J,heats,yerr=heaterrs,marker='o',capsize=3,label=f'MC L={L}')
        print(f'  Ising MC finished L={L}',flush=True)
    if p["h"]==0:
        exactT=np.linspace(min(temps.min(),tc),tc,p["reference_points"],endpoint=False)
        exact=(np.maximum(0,1-np.sinh(2*J/exactT)**(-4)))**.125
        ax[0].plot(exactT/J,exact,'k--',lw=1,label='Infinite-lattice zero-field |m|')
        for panel in ax:panel.axvline(tc/J,color='#66717f',ls=':')
    for panel in ax:panel.set_xlabel('kB T / J');panel.legend(fontsize=9)
    ax[0].set(ylabel='Mean |magnetization per spin|',title=f'Magnetization (h/J={p["h"]/J:g})')
    ax[1].set(ylabel='C / (N kB)',title='Specific heat with sampling errors')
    out.data('ising_2d_monte_carlo_observables',['L','T','mean_abs_m','abs_m_stderr','specific_heat','specific_heat_stderr','energy_per_spin','energy_stderr','binder_ratio','max_tau_int_saved_records'],rows)
    out.data('ising_2d_monte_carlo_samples',['L','T','chain','seed','record','energy_per_spin','magnetization_per_spin'],samples)
    out.figure('ising_2d_magnetization_heat_capacity',fig)
    fig,axes=plt.subplots(1,len(snapshots),figsize=(11.8,4.1),squeeze=False,layout='constrained');snapshotrows=[]
    for panel,(T,s) in zip(axes[0],sorted(snapshots.items())):
        panel.imshow(s,cmap=ListedColormap(['#247a93','#eac2b8']),vmin=-1,vmax=1,origin='lower',interpolation='nearest')
        panel.set(title=f'L={snapshot_size}, T/J={T/J:.3f}',xlabel='x (site)',ylabel='y (site)');panel.grid(False)
        snapshotrows.extend([[T,x,y,int(s[y,x])] for y in range(snapshot_size) for x in range(snapshot_size)])
    out.data('ising_2d_spin_configuration_snapshots',['T','x','y','spin'],snapshotrows)
    out.figure('ising_2d_spin_snapshots_temperature',fig)
    return dict(peak_specific_heat=float(max(r[4] for r in rows)),mean_abs_magnetization=float(np.mean([r[2] for r in rows])))
