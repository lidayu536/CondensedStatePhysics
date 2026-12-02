"""Run and plot graphene; use the unified CLI from the repository root."""
import numpy as np
from simulations.common.output import plt, COLORS
from . import model as M

CASE = {'key': 'graphene',
 'title': '蜂窝模型：Dirac 锥与子格质量',
 'chapter': '32-honeycomb-graphene',
 'method': '显式三个最近邻键的两带模型；可配置各向异性与动量路径。',
 'reading': '左图看 K 点的线性交叉和质量开隙；右图用数值切线与 3t/2 的 Dirac 斜率核对。',
 'limits': '只含单层、无自旋最近邻轨道；没有把完整材料、zigzag/armchair 边缘或自旋轨道效应纳入。',
 'order': 9}

from simulations.common.configuration import grid,positive,sizes,bounded,solver

def validate_config(p):
    positive(p,"t","bond_length","path_points")
    if len(p["hopping_ratios"])!=3:raise ValueError("Three bond hopping ratios are required")
    if len(p["path"])<2 or any(n not in ("Gamma","K","M") for n in p["path"]+[p["cut_node"]]):raise ValueError("Path nodes are Gamma, K and M")
    if len(p["cut_direction"])!=2 or np.linalg.norm(p["cut_direction"])==0:raise ValueError("Nonzero two-dimensional cut direction required")
    grid(p["cut_q"])


def run(out,p):
    a=p["bond_length"];t=p["t"];nodes={"Gamma":np.zeros(2),"K":M.KPOINT/a,"M":M.MPOINT/a}
    path=[nodes[name] for name in p["path"]];points=[];dist=[];ticks=[0.];length=0.
    for left,right in zip(path,path[1:]):
        for s in np.linspace(0,1,p["path_points"],endpoint=False):
            points.append((1-s)*left+s*right);dist.append(length+s*np.linalg.norm(right-left))
        length+=np.linalg.norm(right-left);ticks.append(length)
    points.append(path[-1]);dist.append(length);points=np.array(points);dist=np.array(dist)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[]
    for i,mass in enumerate(p["masses"]):
        e=M.energy(points,t,mass,a,p["hopping_ratios"]);style='-' if i%2==0 else '--'
        ax[0].plot(dist*a,e/t,style,label=f'm/t={mass/t:g}');ax[0].plot(dist*a,-e/t,style,color=ax[0].lines[-1].get_color())
        rows.extend([[mass,d,k[0],k[1],value] for d,k,value in zip(dist,points,e)])
    ax[0].set(xticks=np.array(ticks)*a,xticklabels=p["path"],ylabel='Energy / t',title='Honeycomb bands and mass gap');ax[0].legend()
    q=grid(p["cut_q"]);direction=np.array(p["cut_direction"],dtype=float);direction/=np.linalg.norm(direction)
    k=nodes[p["cut_node"]]+q[:,None]*direction;energy=M.energy(k,t,p["cut_mass"],a,p["hopping_ratios"])
    ax[1].plot(q*a,energy/t,label='Exact tight-binding cut')
    linear=np.full(len(q),np.nan)
    if p["cut_node"]=="K" and p["cut_mass"]==0 and np.allclose(p["hopping_ratios"],p["hopping_ratios"][0]):
        linear=1.5*t*abs(p["hopping_ratios"][0])*a*abs(q)
        ax[1].plot(q*a,linear/t,'--',label='Isotropic Dirac limit')
    ax[1].set(xlabel='q aCC near cut node',ylabel='Positive-band energy / t',title='Local momentum cut');ax[1].legend()
    out.data('graphene_high_symmetry_bands',['mass','path_distance','kx','ky','positive_energy'],rows)
    out.data('graphene_dirac_velocity_cut',['q','positive_energy','linear_limit'],[[x,y,z if np.isfinite(z) else ''] for x,y,z in zip(q,energy,linear)])
    out.figure('graphene_bands_dirac_cone_mass_gap',fig)
    return dict(min_cut_energy=float(energy.min()),max_path_energy=float(max(r[4] for r in rows)))
