"""Run and plot ising_2d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M
from matplotlib.colors import ListedColormap
from simulations.common.statistics import blocked_estimate, tau_int

CASE = {'key': 'ising_2d_mc',
 'title': '二维 Ising：真正运行 Monte Carlo',
 'chapter': '33-ising-monte-carlo',
 'method': '周期偶数方格的棋盘 Metropolis；三条独立链；分块 jackknife 与链间误差比较。',
 'parameters': 'J=kB=1；L=12,24；10 个温度；每链热化 800 sweep，再测量 1600 sweep、每 4 sweep 记录；分块 20 个记录；3 '
               '个固定种子。',
 'reading': '磁化绝对值在临界区随尺寸平滑变化，比热出现有限峰；构型图展示低温磁畴、中间临界纹理与高温无序。',
 'limits': '有限网格无真正非解析相变；误差条是有限采样估计，临界慢化可能使其偏小，不能用两种尺寸和短链精确拟合 Tc 或临界指数。',
 'order': 10}

def run(out):
    tc=2/np.log(1+np.sqrt(2));temps=np.array([1.5,1.8,2.05,2.2,tc,2.35,2.5,2.8,3.2,3.5])
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];samples=[];snapshots={}
    for L in (12,24):
        mags=[];magerrs=[];heats=[];heaterrs=[]
        for ti,T in enumerate(temps):
            chains=[]
            for repeat in range(3):
                seed=20261202+100000*L+1000*ti+repeat
                records,spins=M.ising_metropolis(L,float(T),seed);chains.append(records)
                samples.extend([[L,T,repeat,seed,i,e,m] for i,(e,m) in enumerate(records)])
                if L==24 and repeat==0 and ti in (0,4,9):snapshots[float(T)]=spins.copy()
            chains=np.array(chains)
            mag,magerr=blocked_estimate(chains,lambda x:np.mean(abs(x[:,1])))
            heat,heaterr=blocked_estimate(chains,lambda x:L*L*np.var(x[:,0])/T**2)
            energy,energyerr=blocked_estimate(chains,lambda x:np.mean(x[:,0]))
            binder=1-np.mean(chains[:,:,1]**4)/(3*np.mean(chains[:,:,1]**2)**2)
            tau=max(tau_int(abs(c[:,1])) for c in chains)
            rows.append([L,T,mag,magerr,heat,heaterr,energy,energyerr,binder,tau])
            mags.append(mag);magerrs.append(magerr);heats.append(heat);heaterrs.append(heaterr)
        ax[0].errorbar(temps,mags,yerr=magerrs,marker='o',capsize=3,label=f'MC L={L}')
        ax[1].errorbar(temps,heats,yerr=heaterrs,marker='o',capsize=3,label=f'MC L={L}')
        print(f'  Ising MC finished L={L}',flush=True)
    exactT=np.linspace(1.5,tc,200,endpoint=False);exact=(1-np.sinh(2/exactT)**(-4))**.125
    ax[0].plot(exactT,exact,'k--',lw=1,label='Infinite-lattice exact |m|')
    for a in ax:a.axvline(tc,color='#66717f',ls=':');a.set_xlabel('kB T / J');a.legend(fontsize=9)
    ax[0].set(ylabel='Mean |magnetization per spin|',title='Finite-size magnetization')
    ax[1].set(ylabel='C / (N kB)',title='Specific heat with error bars')
    out.data('ising_2d_monte_carlo_observables',['L','T','mean_abs_m','abs_m_stderr','specific_heat','specific_heat_stderr','energy_per_spin','energy_stderr','binder_ratio','max_tau_int_saved_records'],rows)
    out.data('ising_2d_monte_carlo_samples',['L','T','chain','seed','record','energy_per_spin','magnetization_per_spin'],samples)
    out.figure('ising_2d_magnetization_heat_capacity',fig)
    fig,axes=plt.subplots(1,3,figsize=(11.8,4.1),layout='constrained')
    snapshotrows=[]
    for a,(T,s) in zip(axes,sorted(snapshots.items())):
        a.imshow(s,cmap=ListedColormap(['#247a93','#eac2b8']),vmin=-1,vmax=1,origin='lower',interpolation='nearest');a.set(title=f'L=24, T/J={T:.3f}',xlabel='x (site)',ylabel='y (site)');a.grid(False)
        snapshotrows.extend([[T,x,y,int(s[y,x])] for y in range(24) for x in range(24)])
    out.data('ising_2d_spin_configuration_snapshots',['T','x','y','spin'],snapshotrows)
    out.figure('ising_2d_spin_snapshots_temperature',fig)
