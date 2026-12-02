"""Run and plot ising_1d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'ising_transfer',
 'title': '一维 Ising：转移矩阵、热容与关联',
 'chapter': '25-ising-transfer',
 'method': '无限链转移矩阵；零场解析式与非零场本征值导数。',
 'reading': '左图把能量和热容随温度的变化分开读，右图看关联长度随降温增长；有限温度没有奇异点。',
 'limits': '展示零场无限链解析结果，不是二维相变，也不把关联长度增长误认为有限温自发磁化。',
 'order': 0}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J");positive(p,"max_distance",zero=True)
    if min(grid(p["temperatures"]))<=0 or min(p["correlation_temperatures"])<=0:raise ValueError("Temperatures must be positive")


from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"J");positive(p,"max_distance",zero=True)
    if min(grid(p["temperatures"]))<=0 or min(p["correlation_temperatures"])<=0:raise ValueError("Temperatures must be positive")


def run(out,p):
    J,h=p["J"],p["h"];T=grid(p["temperatures"])
    u,cv,mag,_=M.thermodynamics(T,J,h)
    out.data('ising_1d_thermodynamics',['T','energy_per_site','heat_capacity_per_site','magnetization'],zip(T,u,cv,mag))
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    ax[0].plot(T/J,u/J,label=r'$u/J$');ax[0].plot(T/J,cv,label=r'$C/(Nk_B)$')
    ax[0].set(xlabel=r'$k_BT/J$',ylabel='Thermodynamic quantity',title=f'Infinite chain (h/J={h/J:g})');ax[0].legend()
    rows=[]
    for temperature in p["correlation_temperatures"]:
        _,_,m,ratio=M.thermodynamics(np.array([temperature]),J,h)
        r=np.arange(p["max_distance"]+1);c=m[0]**2+(1-m[0]**2)*ratio[0]**r
        ax[1].plot(r,c,'o-',ms=3,label=f'T/J={temperature/J:g}')
        rows.extend([[temperature,int(a),b] for a,b in zip(r,c)])
    ax[1].set(xlabel='Separation r (sites)',ylabel=r'$\langle s_0s_r\rangle$',title='Correlations at finite T')
    if np.all(np.array(rows)[:,2]>0):ax[1].set_yscale('log')
    ax[1].legend();out.data('ising_1d_correlations',['T','distance','correlation'],rows)
    out.figure('ising_transfer_thermodynamics_correlations',fig)
    return dict(min_energy_per_site=float(u.min()),peak_specific_heat=float(cv.max()))
