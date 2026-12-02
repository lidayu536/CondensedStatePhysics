"""Run and plot graphene; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from simulations.common.numerics import low_eigensystem
from . import model as M

CASE = {'key': 'graphene',
 'title': '蜂窝模型：Dirac 锥与子格质量',
 'chapter': '32-honeycomb-graphene',
 'method': '显式最近邻几何的 2×2 Bloch 矩阵；高对称路径与 K 点局域展开。',
 'parameters': '最近邻距离 aCC=1、t=1；Γ→K→M→Γ；比较子格质量 m=0 与 0.3。',
 'reading': '左图看 K 点的线性交叉和质量开隙；右图用数值切线与 3t/2 的 Dirac 斜率核对。',
 'limits': '只含单层、无自旋最近邻轨道；没有把完整材料、zigzag/armchair 边缘或自旋轨道效应纳入。',
 'order': 9}

def run(out):
    nodes=[np.zeros(2),M.KPOINT,M.MPOINT,np.zeros(2)];points=[];dist=[];ticks=[0.];length=0.
    for i in range(3):
        for s in np.linspace(0,1,100,endpoint=False):points.append((1-s)*nodes[i]+s*nodes[i+1]);dist.append(length+s*np.linalg.norm(nodes[i+1]-nodes[i]))
        length+=np.linalg.norm(nodes[i+1]-nodes[i]);ticks.append(length)
    points.append(nodes[-1]);dist.append(length);points=np.array(points);dist=np.array(dist)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[]
    for mass,style in ((0.,'-'),(.3,'--')):
        e=np.sqrt(abs(M.graphene_f(points))**2+mass**2)
        ax[0].plot(dist,e,style,label=f'm/t={mass:g}');ax[0].plot(dist,-e,style,color=ax[0].lines[-1].get_color())
        rows.extend([[mass,d,k[0],k[1],value] for d,k,value in zip(dist,points,e)])
    ax[0].set(xticks=ticks,xticklabels=['Gamma','K','M','Gamma'],ylabel='Energy / t',title='Honeycomb bands and mass gap');ax[0].legend()
    q=np.linspace(-.25,.25,301);k=M.KPOINT+np.column_stack([q,np.zeros_like(q)]);energy=abs(M.graphene_f(k))
    ax[1].plot(q,energy,label='Exact tight-binding cut');ax[1].plot(q,1.5*abs(q),'--',label='Dirac limit: (3/2)|q|')
    ax[1].set(xlabel='qx aCC near K',ylabel='Positive-band energy / t',title='Dirac linearization near K');ax[1].legend()
    out.data('graphene_high_symmetry_bands',['mass','path_distance','kx','ky','positive_energy'],rows)
    out.data('graphene_dirac_velocity_cut',['qx','positive_energy','linear_limit'],zip(q,energy,1.5*abs(q)))
    out.figure('graphene_bands_dirac_cone_mass_gap',fig)
