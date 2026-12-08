"""Finite Pauli-chain ED compared with an independent JW energy sum."""
import numpy as np
from simulations.common.output import plt
from simulations.common.configuration import grid
from simulations.studies import read_rows,finite_positive,require
from . import model as M

STUDY=dict(key='tfim_field_study',chapter='26-transverse-ising',section=3,
 title='横场逐步增强时：有限谱怎样接近量子临界图像',
 method='直接建立 2ᴸ 维 Pauli 自旋矩阵并完整对角化；用偶宇称反周期 JW 网格独立核对基态能。',
 reading='上图为每点基态能量，下图明确区分有限链最低两态能差与热力学准粒子体隙。',
 limits='有限链最低隙可反映有序区的宇称双态隧穿，不能一律解释为体激发隙；两个小尺寸不用于拟合临界指数。J 是 Pauli 模型交换，不与 S=σ/2 链混用。',
 config='studies/illustrated.json',
 figure_notes={'tfim_field_ground_energy_finite_bulk_gaps.png':'实线点来自自旋矩阵对角化。下图虚线 2J|1−g| 是无限链准粒子参考，并非应与有限最低两态差重合的曲线；尤其在有序区，两种“隙”回答不同问题。'})

def describe(p):return f'Pauli 模型 J={p["J"]}; L={p["sizes"]}; 周期边界; g 网格={p["g_values"]}'
def validate_config(p):
    finite_positive(p,'J','check_tolerance')
    require(p['periodic'] is True,'JW cross-check is defined for periodic even chains')
    require(len(p['sizes'])>=1,'Use at least one chain size')
    require(all(isinstance(L,int) and L%2==0 and 4<=L<=10 for L in p['sizes']),'Dense ED supports even sizes 4..10')
    require(all(g>=0 for g in grid(p['g_values'])),'This field scan uses g>=0')

def run(out,p):
    gs=grid(p['g_values']);rows=[];fig,ax=plt.subplots(2,1,figsize=(8,8.5),layout='constrained')
    for L in p['sizes']:
        ground=[];gap=[]
        for g in gs:
            e=np.linalg.eigvalsh(M.tfim(L,float(g),J=p['J'],periodic=p['periodic']).toarray())
            ground.append(e[0]/(L*p['J']));gap.append(max(0.,e[1]-e[0])/p['J'])
            rows.append([L,g,float(e[0]),float(e[1]),float(max(0.,e[1]-e[0])),float(2*p['J']*abs(1-g))])
        ax[0].plot(gs,ground,'o-',ms=3,label=f'Spin ED, L={L}')
        ax[1].plot(gs,gap,'o-',ms=3,label=f'Finite E1-E0, L={L}')
    ax[1].plot(gs,2*abs(1-gs),'--',color='black',label='Infinite bulk quasiparticle gap')
    for a in ax:a.axvline(1,color='#7d8794',ls=':',lw=1);a.legend(fontsize=11)
    ax[0].set(xlabel='Transverse field g = h / J',ylabel='Ground energy / (L J)',title='Finite periodic spin chains')
    ax[1].set(xlabel='Transverse field g = h / J',ylabel='Energy scale / J',title='Two meanings of a gap')
    out.data('tfim_field_finite_spin_spectrum',['sites','g','E0','E1','finite_first_gap','infinite_bulk_gap'],rows)
    out.figure('tfim_field_ground_energy_finite_bulk_gaps',fig)
    return dict(points=len(rows),largest_hilbert_dimension=2**max(p['sizes']))

def validate(directory,p):
    rows=read_rows(directory,'tfim_field_finite_spin_spectrum');error=0.;zero_error=0.
    for r in rows:
        L=int(r['sites']);g=float(r['g']);k=(2*np.arange(L)+1)*np.pi/L
        jw=-p['J']*np.sqrt(1+g*g-2*g*np.cos(k)).sum()
        error=max(error,abs(float(r['E0'])-jw))
        require(float(r['finite_first_gap'])>=0,'Unsorted finite ED spectrum')
        if g==0:zero_error=max(zero_error,abs(float(r['E0'])+p['J']*L))
    require(error<p['check_tolerance']*max(p['sizes'])*p['J'],'Independent JW even-sector ground sum mismatch')
    return dict(passed=True,spin_ed_vs_jw_ground_error=float(error),zero_field_classical_energy_error=float(zero_error))
