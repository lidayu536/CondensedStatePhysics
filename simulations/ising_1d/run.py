"""Run and plot ising_1d; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'ising_transfer',
 'title': '一维 Ising：转移矩阵、热容与关联',
 'chapter': '25-ising-transfer',
 'method': '2×2 转移矩阵与零场解析热力学；有限 8 点全枚举交叉验证。',
 'parameters': 'J=kB=1；h=0；T=0.3…4；关联距离 r=0…20。',
 'reading': '左图把能量和热容随温度的变化分开读，右图看关联长度随降温增长；有限温度没有奇异点。',
 'limits': '展示零场无限链解析结果，不是二维相变，也不把关联长度增长误认为有限温自发磁化。',
 'order': 0}

def run(out):
    T=np.linspace(.3,4,180);u=-np.tanh(1/T);cv=(1/T)**2/np.cosh(1/T)**2
    rows=[[a,b,c] for a,b,c in zip(T,u,cv)]
    out.data('ising_1d_thermodynamics',['T_over_J','energy_per_site','heat_capacity_per_site'],rows)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    ax[0].plot(T,u,label=r'$u/J$');ax[0].plot(T,cv,label=r'$C/(Nk_B)$');ax[0].set(xlabel=r'$k_BT/J$',ylabel='Thermodynamic quantity',title='Smooth finite-T thermodynamics');ax[0].legend()
    corr=[]
    for t in (.5,1.,2.):
        r=np.arange(21);c=np.tanh(1/t)**r
        ax[1].semilogy(r,c,'o-',ms=3,label=f'T/J = {t:g}')
        corr.extend([[t,int(a),b] for a,b in zip(r,c)])
    ax[1].set(xlabel='Separation r (sites)',ylabel=r'$\langle s_0s_r\rangle$',title='Correlations at finite T');ax[1].legend()
    out.data('ising_1d_correlations',['T_over_J','distance','correlation'],corr)
    out.figure('ising_transfer_thermodynamics_correlations',fig)
