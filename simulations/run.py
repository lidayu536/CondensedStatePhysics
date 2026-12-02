"""Run bounded lattice-model examples and export data, figures and provenance.

Usage: python simulations/run.py [--case all|ssh_open|...] [--output PATH]
The default dated directory is the versioned teaching run, not a material fit.
"""
import os
for _key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ.setdefault(_key,'1')
from pathlib import Path
import sys,json,csv,time,argparse,platform
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal
from scipy.sparse.linalg import eigsh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from simulations import models as M

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18,'axes.titleweight':'bold','savefig.bbox':'tight','savefig.pad_inches':.18,'svg.hashsalt':'csp-classic-models-v2'})
COLORS=['#c7422c','#247a93','#6c559a','#30816a']
plt.rcParams['axes.prop_cycle']=plt.cycler(color=COLORS)
CASES={}

def case(key,title,chapter,method,parameters,reading,limits):
    def decorate(fn):
        CASES[key]={'key':key,'title':title,'chapter':chapter,'method':method,'parameters':parameters,'reading':reading,'limits':limits,'run':fn}
        return fn
    return decorate

class Output:
    def __init__(self,directory):
        self.path=directory;self.figure_files=[];self.data_files=[]
        (directory/'figures').mkdir(parents=True,exist_ok=True)
        (directory/'data').mkdir(exist_ok=True)
    def data(self,name,header,rows):
        target=self.path/'data'/f'{name}_metrics.csv'
        with target.open('w',newline='',encoding='utf-8') as handle:
            writer=csv.writer(handle,lineterminator='\n');writer.writerow(header);writer.writerows(rows)
        self.data_files.append(target.relative_to(ROOT).as_posix())
    def figure(self,name,fig):
        for extension in ('png','svg'):
            target=self.path/'figures'/f'{name}.{extension}'
            fig.savefig(target,dpi=165,metadata={'Software':'Condensed-state physics tutorial'} if extension=='png' else {'Date':None,'Creator':'Condensed-state physics tutorial'})
            if extension=='svg':
                # Matplotlib path lines have trailing spaces; normalize for clean Git diffs.
                svg='\n'.join(line.rstrip() for line in target.read_text(encoding='utf-8').splitlines())+'\n'
                target.write_text(svg,encoding='utf-8',newline='\n')
            self.figure_files.append(target.relative_to(ROOT).as_posix())
        plt.close(fig)

def low_eigensystem(H,count=3):
    if H.shape[0]<=32:
        values,vectors=np.linalg.eigh(H.toarray() if hasattr(H,'toarray') else H)
        return values[:count],vectors[:,:count]
    values,vectors=eigsh(H,k=count,which='SA',tol=1e-11,v0=np.random.default_rng(137).normal(size=H.shape[0]))
    order=np.argsort(values)
    return values[order],vectors[:,order]

@case('ising_transfer','一维 Ising：转移矩阵、热容与关联','25-ising-transfer','2×2 转移矩阵与零场解析热力学；有限 8 点全枚举交叉验证。','J=kB=1；h=0；T=0.3…4；关联距离 r=0…20。','左图把能量和热容随温度的变化分开读，右图看关联长度随降温增长；有限温度没有奇异点。','展示零场无限链解析结果，不是二维相变，也不把关联长度增长误认为有限温自发磁化。')
def ising_transfer(out):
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

@case('tfim_ed','横场 Ising：有限链能隙与量子涨落','26-transverse-ising','稀疏精确对角化；与周期链偶宇称自由费米能量比较。','Pauli 约定；J=1；周期 L=6,8,10；h/J=0.2…1.8。','左图区分最低双态劈裂与更高激发；右图展示横向场极化。虚线 g=1 是无限链临界参考，不是有限链奇点。','有序侧 E1−E0 可来自对称态双重态劈裂，不能当作体准粒子能隙；有限 L 只展示前兆。')
def tfim_ed(out):
    gvalues=np.unique(np.r_[np.linspace(.2,1.8,33),1.]);rows=[]
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    for L in (6,8,10):
        first=[];second=[];mag=[]
        states=np.arange(1<<L)
        for g in gvalues:
            e,v=low_eigensystem(M.tfim(L,g),3);psi=v[:,0]
            mx=sum(np.vdot(psi,psi[states^(1<<j)]).real for j in range(L))/L
            gaps=np.maximum(e[1:]-e[0],0)
            first.append(gaps[0]);second.append(gaps[1]);mag.append(mx)
            k=(2*np.arange(L)+1)*np.pi/L
            jw=-np.sqrt(1+g*g-2*g*np.cos(k)).sum()
            assert abs(e[0]-jw)<1e-8
            rows.append([L,g,e[0]/L,*gaps,mx,e[0]-jw])
        line=ax[0].plot(gvalues,first,label=f'L={L}, E1-E0')[0]
        if L==10:ax[0].plot(gvalues,second,'--',color=line.get_color(),label='L=10, E2-E0')
        ax[1].plot(gvalues,mag,label=f'L={L}')
    for a in ax:a.axvline(1,color='#66717f',ls=':',label=None)
    ax[0].set(xlabel='g = h/J',ylabel='Finite-size gap / J',title='Finite-size energy gaps');ax[0].legend(fontsize=9)
    ax[1].set(xlabel='g = h/J',ylabel=r'$\langle\sigma^x\rangle$',title='Transverse polarization');ax[1].legend()
    out.data('transverse_ising_finite_size',['L','g','E0_per_site','E1_minus_E0','E2_minus_E0','magnetization_x','ED_minus_JW_energy'],rows)
    out.figure('transverse_ising_gaps_polarization',fig)

@case('xxz_ed','XXZ 与 XY：自旋关联和自由配对映射','27-spin-chains','XXZ 在总 Sz=0 扇区稀疏对角化；XY 用完整自旋矩阵与等价开放 BdG 矩阵交叉核对。','S=σ/2、J=1；XXZ 周期 L=8,10、Δ=−0.8…2；XY 开放 L=8,24、h=0.3、γ=0…1。','XXZ 图左侧跟随基态能量，右侧交错符号反映反铁磁关联；另一组 XY 图对比体准粒子色散和独立自旋/BdG 计算的基态能量。','XXZ 只求一个磁化扇区，不扫描 Δ<−1 的铁磁基态；XY 不守恒 Sz，使用完整基底。两种各向异性 Δ 与 γ 不能混同。')
def xxz_ed(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[]
    for L in (8,10):
        ds=np.linspace(-.8,2,29);energies=[]
        for d in ds:
            h,basis=M.xxz(L,d);e,v=low_eigensystem(h,2);energies.append(e[0]/L);rows.append([L,d,e[0]/L,e[1]-e[0]])
        ax[0].plot(ds,energies,label=f'L={L}')
    ax[0].set(xlabel=r'Anisotropy $\Delta$',ylabel='E0 / (LJ)',title='Ground energy (Sz = 0)');ax[0].legend()
    correlations=[];L=10
    for d in (0.,1.,2.):
        h,basis=M.xxz(L,d);e,v=low_eigensystem(h,1);prob=np.abs(v[:,0])**2
        z=np.array([[.5-((s>>j)&1) for s in basis] for j in range(L)])
        corr=np.array([sum(np.dot(prob,z[j]*z[(j+r)%L]) for j in range(L))/L for r in range(L//2+1)])
        ax[1].plot(np.arange(len(corr)),corr,'o-',label=f'Delta={d:g}')
        correlations.extend([[d,r,c] for r,c in enumerate(corr)])
    ax[1].axhline(0,color='#66717f',lw=.8);ax[1].set(xlabel='Separation r (sites)',ylabel=r'$\langle S^z_jS^z_{j+r}\rangle$',title='Finite-chain spin correlations');ax[1].legend()
    out.data('xxz_ground_state_scan',['L','delta','E0_per_site','sector_gap'],rows)
    out.data('xxz_spin_correlations',['delta','distance','correlation_zz'],correlations)
    out.figure('xxz_energy_spin_correlations',fig)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');bands=[];ground=[]
    k=np.linspace(-np.pi,np.pi,401);field=.3
    for gamma in (0.,.5,1.):
        hblocks=(np.cos(k)-field)[:,None,None]*M.SZ+(gamma*np.sin(k))[:,None,None]*M.SY
        positive=np.linalg.eigvalsh(hblocks)[:,1]
        ax[0].plot(k,positive,label=f'gamma={gamma:g}');bands.extend([[gamma,q,e] for q,e in zip(k,positive)])
    gammas=np.linspace(0,1,21)
    for L in (8,24):
        energies=[]
        for gamma in gammas:
            bdg=np.linalg.eigvalsh(M.kitaev(L,field,t=-.5,delta=gamma/2));e0=-bdg[L:].sum()/2;energies.append(e0/L)
            spin=low_eigensystem(M.xy_spin(L,gamma,h=field),1)[0][0] if L==8 else None
            if spin is not None:assert abs(spin-e0)<1e-8
            ground.append([L,gamma,e0/L,spin/L if spin is not None else ''])
        ax[1].plot(gammas,energies,label=f'Open BdG L={L}')
        if L==8:ax[1].plot(gammas,energies,'o',ms=3,label='Independent spin ED L=8')
    ax[0].set(xlabel='Momentum k',ylabel='Positive quasiparticle energy / J',title='XY anisotropy opens a pairing gap');ax[0].legend()
    ax[1].set(xlabel='XY anisotropy gamma',ylabel='E0 / (LJ)',title='Spin ED and fermion BdG agree');ax[1].legend(fontsize=9)
    out.data('xy_anisotropy_quasiparticle_bands',['gamma','k','positive_energy'],bands)
    out.data('xy_spin_bdg_ground_energy',['L','gamma','bdg_E0_per_site','spin_ED_E0_per_site'],ground)
    out.figure('xy_anisotropy_bands_spin_bdg_comparison',fig)

@case('ssh_open','SSH 开链：端态与有限尺寸劈裂','28-ssh-boundaries','开放 24 胞实空间矩阵对角化，按两端权重着色。','t2=1；t1/t2=0.2…1.8；48 个无自旋轨道；无交错势。','左图中间隙内的分支在弱胞内键侧出现；右图比较最靠近零能的两态子空间密度，避免简并态基底任意性。','固定截断 A1−B1…AN−BN；色彩只标边缘权重；小非零劈裂不是拓扑相消失的证据。')
def ssh_open(out):
    ratios=np.linspace(.2,1.8,65);rows=[];fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained')
    for r in ratios:
        e,v=np.linalg.eigh(M.ssh(24,r,1));weight=np.abs(v[[0,1,-2,-1]])**2;weight=weight.sum(axis=0)
        ax[0].scatter(np.full(len(e),r),e,c=weight,vmin=0,vmax=1,cmap='magma',s=5,rasterized=True)
        rows.extend([[r,i,x,w] for i,(x,w) in enumerate(zip(e,weight))])
    ax[0].axvline(1,ls=':',color='#66717f');ax[0].set(xlabel='t1 / t2',ylabel='Energy / t2',title='Open SSH spectrum (edge weight)')
    density=[]
    for r in (.5,1.5):
        e,v=np.linalg.eigh(M.ssh(24,r,1));idx=np.argsort(abs(e))[:2];p=(abs(v[:,idx])**2).sum(axis=1)/2
        ax[1].plot(np.arange(1,49),p,'o-',ms=3,label=f't1/t2={r:g}')
        density.extend([[r,j+1,x] for j,x in enumerate(p)])
        assert abs(p.sum()-1)<1e-12
    ax[1].set(xlabel='Orbital index',ylabel='Normalized two-state density',title='Near-zero spatial density');ax[1].legend()
    out.data('ssh_open_spectrum_edge_weight',['t1_over_t2','level','energy','edge_weight'],rows)
    out.data('ssh_near_zero_subspace_density',['t1_over_t2','orbital','density'],density)
    out.figure('ssh_open_spectrum_boundary_density',fig)

@case('anderson_1d','Anderson 链：随机波函数与 IPR','19-disorder','三对角本征求解；32 个独立无序样本并比较三个尺寸。','t=1；开链 L=64,128,256；W=0,0.5,1,2,4,6；wj 均匀分布于 [−W/2,W/2]；种子 41000+1000L+100W+sample。','左图是单个样本带中心附近态的对数概率；右图是带中心附近 8 个态的平均 IPR，再对样本平均。误差条为样本均值标准误。','有限尺寸和有限样本仅展示局域化趋势，不从这张图拟合普遍临界点或声称发现一维金属相。左图概率在 10⁻¹⁶ 处设置显示下限，CSV 中保留未裁剪数值。')
def anderson_1d(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];wave=[]
    for W in (.5,2.,6.):
        rng=np.random.default_rng(42128);onsite=rng.uniform(-W/2,W/2,128)
        e,v=eigh_tridiagonal(onsite,-np.ones(127));idx=np.argmin(abs(e));p=abs(v[:,idx])**2
        ax[0].semilogy(np.arange(128),np.maximum(p,1e-16),label=f'W/t={W:g}')
        wave.extend([[W,j,e[idx],value] for j,value in enumerate(p)])
    for L in (64,128,256):
        ws=[0,.5,1,2,4,6];means=[];errors=[]
        for W in ws:
            values=[]
            for sample in range(32):
                seed=41000+1000*L+int(100*W)+sample;rng=np.random.default_rng(seed)
                onsite=rng.uniform(-W/2,W/2,L)
                e,v=eigh_tridiagonal(onsite,-np.ones(L-1),select='i',select_range=(L//2-4,L//2+3))
                ipr=float(np.mean(np.sum(abs(v)**4,axis=0)));values.append(ipr)
                rows.append([L,W,sample,seed,ipr])
            means.append(np.mean(values));errors.append(np.std(values,ddof=1)/np.sqrt(len(values)))
        ax[1].errorbar(ws,means,yerr=errors,marker='o',capsize=3,label=f'L={L}')
    ax[0].set(xlabel='Site j',ylabel='Probability (log scale)',title='One sample: disorder strengths');ax[0].legend()
    ax[1].set(xlabel='Disorder width W / t',ylabel='Mean IPR near E = 0',title='Disorder-averaged IPR');ax[1].legend()
    out.data('anderson_sample_wavefunctions',['W','site','energy','probability'],wave)
    out.data('anderson_ipr_disorder_samples',['L','W','sample','seed','mean_ipr_8_states'],rows)
    out.figure('anderson_wavefunctions_ipr_size_scaling',fig)

@case('kitaev_bdg','Kitaev 链：BdG 谱与端部零模','29-kitaev-chain','开放链 BdG 厄米对角化，并验证粒子—空穴对称性。','L=48；t=1；Δ=0.7；μ=−3…3；Nambu 顺序为全部粒子分量后接全部空穴分量。','左图看到 |μ|<2 区间的近零能态，右图比较近零子空间在两端与平庸区中的分布。','BdG 的正负能量是冗余表示，不是两倍的独立粒子数；端模的存在不自动意味着可容错的实际器件。')
def kitaev_bdg(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[];L=48
    for mu in np.linspace(-3,3,81):
        e,v=np.linalg.eigh(M.kitaev(L,mu));density=abs(v[:L])**2+abs(v[L:])**2
        weight=density[[0,1,-2,-1]].sum(axis=0)
        ax[0].scatter(np.full(len(e),mu),e,c=weight,cmap='magma',vmin=0,vmax=1,s=4,rasterized=True)
        rows.extend([[mu,j,value,w] for j,(value,w) in enumerate(zip(e,weight))])
    for x in (-2,2):ax[0].axvline(x,ls=':',color='#66717f')
    ax[0].set(xlabel='Chemical potential mu / t',ylabel='BdG energy / t',title='Open-chain BdG spectrum',ylim=(-5.2,5.2))
    densityrows=[]
    for mu in (0.,2.7):
        e,v=np.linalg.eigh(M.kitaev(L,mu));idx=np.argsort(abs(e))[:2]
        p=(abs(v[:L,idx])**2+abs(v[L:,idx])**2).sum(axis=1)/2
        ax[1].plot(np.arange(1,L+1),p,'o-',ms=3,label=f'mu/t={mu:g}')
        densityrows.extend([[mu,j+1,value] for j,value in enumerate(p)])
        assert abs(p.sum()-1)<1e-12
    ax[1].set(xlabel='Site j',ylabel='Normalized Nambu subspace density',title='Near-zero boundary density');ax[1].legend()
    out.data('kitaev_bdg_spectrum_edge_weight',['mu','level','energy','edge_weight'],rows)
    out.data('kitaev_near_zero_spatial_density',['mu','site','density'],densityrows)
    out.figure('kitaev_bdg_spectrum_majorana_boundary_density',fig)

@case('hubbard_ed','Hubbard：二聚体与六点链的电荷代价','30-hubbard-chain','固定 Nup、Ndown 的费米 Fock 基底精确对角化；二聚体解析式交叉验证。','t=1；二聚体开边界、N=2；六点环 N=5,6,7；U=0,1,2,4,6,8,12。','左图比较二聚体精确自旋隙和强耦合 4t²/U；右图比较有限六点链的加减粒子代价与双占据。','六点环在 U=0 就有壳层间隔；有限 Δc 不是直接证明无限链 Mott 隙，也不能用二聚体替代整条链。')
def hubbard_ed(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.5),layout='constrained');rows=[]
    us=np.linspace(0,12,100);gap=(np.sqrt(us*us+16)-us)/2
    ax[0].plot(us,gap,label='Exact dimer triplet gap');positive=us[us>=1];ax[0].plot(positive,4/positive,'--',label='Strong-coupling 4t^2/U');ax[0].set(xlabel='U / t',ylabel='Spin gap / t',title='Dimer spin gap',ylim=(0,2.6));ax[0].legend()
    gaps=[];doubles=[];scan=[0,1,2,4,6,8,12]
    for U in scan:
        h,basis=M.hubbard(6,U,3,3);e,v=low_eigensystem(h,1)
        prob=abs(v[:,0])**2;D=np.dot(prob,[((s&63)&(s>>6)).bit_count()/6 for s in basis])
        ep=low_eigensystem(M.hubbard(6,U,4,3)[0],1)[0][0];em=low_eigensystem(M.hubbard(6,U,3,2)[0],1)[0][0]
        charge=ep+em-2*e[0];gaps.append(charge);doubles.append(D);rows.append([U,e[0]/6,charge,D])
    ax[1].plot(scan,gaps,'o-',label='Finite-ring charge cost');ax[1].set(xlabel='U / t',ylabel='Charge cost / t',title='Six-site charge and double occupancy')
    right=ax[1].twinx();right.plot(scan,doubles,'s--',color=COLORS[1],label='Double occupancy');right.set_ylabel('Double occupancy per site',color=COLORS[1]);right.grid(False)
    ax[1].legend(loc='upper left',fontsize=9);right.legend(loc='lower right',fontsize=9)
    out.data('hubbard_dimer_exact_exchange',['U','exact_spin_gap','strong_coupling_gap'],[[u,g,4/u if u>0 else ''] for u,g in zip(us,gap)])
    out.data('hubbard_six_site_charge_cost',['U','E0_per_site','finite_charge_cost','double_occupancy_per_site'],rows)
    out.figure('hubbard_dimer_exchange_chain_charge_cost',fig)

@case('square_lattice','二维方格：费米面与 van Hove 峰','31-square-lattice','均匀二维 k 网格能带、等能线与归一化直方图态密度。','t=1；k 网格 512×512；每胞一个无自旋轨道；比较 t′=0 与 0.3；DOS 分箱宽约 0.04。','左图颜色表示能量，不同等能线对应不同化学势；右图展示鞍点附近 DOS 峰，次近邻跃迁使峰偏离零能。','DOS 峰高依赖网格和分箱，有限图中不是数学无穷；加自旋只改变计数，不改变这个色散形状。')
def square_lattice(out):
    k=np.linspace(-np.pi,np.pi,512,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');energy=M.square_band(kx,ky)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.7),layout='constrained')
    image=ax[0].pcolormesh(k,k,energy.T,shading='auto',cmap='RdBu_r',rasterized=True)
    cs=ax[0].contour(k,k,energy.T,levels=[-3,-1,0,1,3],colors='black',linewidths=.8);ax[0].clabel(cs,fmt='%g',fontsize=9)
    ax[0].set(xlabel='kx a',ylabel='ky a',title='Square-lattice energy contours',aspect='equal');fig.colorbar(image,ax=ax[0],label='Energy / t',shrink=.8)
    rows=[]
    edges=np.linspace(-5.3,4.1,236)
    for tp in (0.,.3):
        e=M.square_band(kx,ky,tp=tp);hist,bins=np.histogram(e,bins=edges,density=True);centers=(bins[:-1]+bins[1:])/2
        ax[1].plot(centers,hist,label=f't prime / t = {tp:g}');rows.extend([[tp,x,d] for x,d in zip(centers,hist)])
        assert abs(np.sum(hist*np.diff(bins))-1)<1e-12
    ax[1].set(xlabel='Energy / t',ylabel='DOS per site (spinless)',title='Density of states (binned)');ax[1].legend()
    out.data('square_lattice_density_of_states',['tprime','energy_bin_center','density_of_states'],rows)
    small=k[::8];xx,yy=np.meshgrid(small,small,indexing='ij');out.data('square_lattice_energy_grid',['kx','ky','energy'],zip(xx.ravel(),yy.ravel(),M.square_band(xx,yy).ravel()))
    out.figure('square_lattice_fermi_contours_density_of_states',fig)

@case('graphene','蜂窝模型：Dirac 锥与子格质量','32-honeycomb-graphene','显式最近邻几何的 2×2 Bloch 矩阵；高对称路径与 K 点局域展开。','最近邻距离 aCC=1、t=1；Γ→K→M→Γ；比较子格质量 m=0 与 0.3。','左图看 K 点的线性交叉和质量开隙；右图用数值切线与 3t/2 的 Dirac 斜率核对。','只含单层、无自旋最近邻轨道；没有把完整材料、zigzag/armchair 边缘或自旋轨道效应纳入。')
def graphene(out):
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

def blocked_estimate(chains,fn,block=20):
    chains=np.asarray(chains);all_samples=chains.reshape(-1,chains.shape[-1]);estimate=fn(all_samples)
    blocks=chains.reshape(-1,block,chains.shape[-1]);total=len(all_samples)
    leave=[]
    for i in range(len(blocks)):
        leave.append(fn(np.concatenate([blocks[:i].reshape(-1,chains.shape[-1]),blocks[i+1:].reshape(-1,chains.shape[-1])],axis=0)))
    leave=np.array(leave)
    jackknife=np.sqrt((len(leave)-1)*np.mean((leave-leave.mean())**2))
    run_values=np.array([fn(chain) for chain in chains]);between=np.std(run_values,ddof=1)/np.sqrt(len(chains))
    return float(estimate),float(max(jackknife,between))

def tau_int(values):
    x=values-values.mean();variance=np.dot(x,x)/len(x)
    if variance<1e-14:return .5
    tau=.5
    for lag in range(1,min(100,len(x)//4)):
        rho=np.dot(x[:-lag],x[lag:])/((len(x)-lag)*variance)
        if rho<=0:break
        tau+=rho
    return float(tau)

@case('ising_2d_mc','二维 Ising：真正运行 Monte Carlo','33-ising-monte-carlo','周期偶数方格的棋盘 Metropolis；三条独立链；分块 jackknife 与链间误差比较。','J=kB=1；L=12,24；10 个温度；每链热化 800 sweep，再测量 1600 sweep、每 4 sweep 记录；分块 20 个记录；3 个固定种子。','磁化绝对值在临界区随尺寸平滑变化，比热出现有限峰；构型图展示低温磁畴、中间临界纹理与高温无序。','有限网格无真正非解析相变；误差条是有限采样估计，临界慢化可能使其偏小，不能用两种尺寸和短链精确拟合 Tc 或临界指数。')
def ising_2d_mc(out):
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

@case('xy_vortices','二维 XY：涡旋对与对数能量','34-xy-bkt','显式离散相位构型、键能求和和闭合回路绕行数。','J=1；开放边界；涡旋对放在半整数坐标；单涡旋 L=16…128。','左图箭头是自旋方向，圆圈标出由相位绕行算出的正负涡旋；右图对比能量与 lnL 的近线性关系。','这是指定构型的能量计算，不是热平衡 Monte Carlo；它解释 BKT 的能熵竞争，不从这些静态图确定 TBKT。')
def xy_vortices(out):
    x=np.arange(-24,25);xx,yy=np.meshgrid(x,x);theta=np.arctan2(yy-.5,xx+8.5)-np.arctan2(yy-.5,xx-8.5)
    charge=M.vorticity(theta);nonzero=np.argwhere(abs(charge)>.5)
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.8),layout='constrained')
    ax[0].pcolormesh(x,x,M.wrap(theta),cmap='twilight',vmin=-np.pi,vmax=np.pi,shading='auto',rasterized=True)
    skip=(slice(None,None,3),slice(None,None,3));ax[0].quiver(xx[skip],yy[skip],np.cos(theta[skip]),np.sin(theta[skip]),color='#182434',pivot='mid',scale=22)
    for y,j in nonzero:
        ax[0].scatter(x[j]+.5,x[y]+.5,s=160,facecolors='none',edgecolors='white',linewidths=2)
        ax[0].text(x[j]+2,x[y]+2,f'{charge[y,j]:+.0f}',color='black',weight='bold',bbox={'facecolor':'white','alpha':.8,'edgecolor':'none'})
    ax[0].set(xlabel='x (lattice sites)',ylabel='y (lattice sites)',title='Vortex pair and plaquette charge',aspect='equal');ax[0].grid(False)
    sizes=np.array([16,24,32,48,64,96,128]);energies=[]
    for L in sizes:
        a=np.arange(L)-(L-1)/2;X,Y=np.meshgrid(a,a);energies.append(M.xy_energy(np.arctan2(Y,X)))
    energies=np.array(energies);fit=np.polyfit(np.log(sizes[-4:]),energies[-4:],1)
    ax[1].plot(np.log(sizes),energies,'o',label='Discrete open-square vortex');ax[1].plot(np.log(sizes),np.polyval(fit,np.log(sizes)),'--',label=f'Last-4 slope = {fit[0]:.3f}; pi = {np.pi:.3f}')
    ax[1].set(xlabel='ln L',ylabel='Excess vortex energy / J',title='Single-vortex energy scaling');ax[1].legend(fontsize=9)
    out.data('xy_single_vortex_energy_size',['L','log_L','excess_energy'],zip(sizes,np.log(sizes),energies))
    out.data('xy_vortex_pair_phase_field',['x','y','theta'],zip(xx.ravel(),yy.ravel(),M.wrap(theta).ravel()))
    out.data('xy_vortex_pair_plaquette_charge',['x','y','charge'],[[x[j]+.5,x[y]+.5,charge[y,j]] for y,j in nonzero])
    assert sorted(np.round(charge[abs(charge)>.5]).astype(int).tolist())==[-1,1]
    out.figure('xy_vortex_pair_logarithmic_energy',fig)

@case('qwz_chern','QWZ：数值 Chern 数与边缘谱','35-chern-models','周期网格 Wilson 链变量（FHS 结构）、两带解析曲率及开放条带对角化。','H=sin kx σx+sin ky σy+(m+cos kx+cos ky)σz；C 网格 31 与 51；条带宽 24。','相图中的整数由本征态重叠计算；曲率图说明拓扑信息分布在哪里；开放条带中的高边缘权重分支连接体带。','约定 A=i⟨u|∂u⟩、kx/ky 正向；m=−2,0,2 处能隙闭合，C 未定义，明确不在这些点硬算整数。')
def qwz_chern(out):
    fig,ax=plt.subplots(2,2,figsize=(11.8,8.8),layout='constrained');rows=[]
    ms=np.linspace(-3,3,61)
    for m in ms:
        if min(abs(m-v) for v in (-2,0,2))<1e-9:
            rows.append([m,'','',0]);continue
        c31=M.qwz_chern(float(m),31);c51=M.qwz_chern(float(m),51);assert abs(c31-c51)<1e-10
        gap=2*min(abs(m+2),abs(m),abs(m-2));rows.append([m,c31,c51,gap]);ax[0,0].plot(m,c51,'o',color=COLORS[0],ms=3)
    for m in (-2,0,2):ax[0,0].axvline(m,color='#66717f',ls=':')
    ax[0,0].set(xlabel='Mass parameter m',ylabel='Lower-band Chern number',title='Numerical Chern number',yticks=[-1,0,1])
    k=np.linspace(-np.pi,np.pi,101,endpoint=False);kx,ky=np.meshgrid(k,k,indexing='ij');d=M.qwz_d(kx,ky,-1)
    dx=np.stack([np.cos(kx),np.zeros_like(kx),-np.sin(kx)],axis=-1);dy=np.stack([np.zeros_like(ky),np.cos(ky),-np.sin(ky)],axis=-1)
    curvature=np.sum(d*np.cross(dx,dy),axis=-1)/(2*np.linalg.norm(d,axis=-1)**3)
    image=ax[0,1].pcolormesh(k,k,curvature.T,cmap='RdBu_r',shading='auto',rasterized=True);fig.colorbar(image,ax=ax[0,1],label='Lower-band curvature',shrink=.85)
    ax[0,1].set(xlabel='kx',ylabel='ky',title='Berry curvature (m = -1)',aspect='equal')
    striprows=[]
    for q in np.linspace(-np.pi,np.pi,101):
        e,v=np.linalg.eigh(M.qwz_strip(q,-1));weight=abs(v[:4])**2+abs(v[-4:])**2;weight=weight.sum(axis=0)
        ax[1,0].scatter(np.full(len(e),q),e,c=weight,cmap='magma',vmin=0,vmax=1,s=5,rasterized=True);striprows.extend([[q,j,value,w] for j,(value,w) in enumerate(zip(e,weight))])
    ax[1,0].set(xlabel='Periodic momentum kx',ylabel='Strip energy',title='Open-strip edge spectrum')
    ax[1,1].plot(ms,[2*min(abs(m+2),abs(m),abs(m-2)) for m in ms]);ax[1,1].set(xlabel='Mass parameter m',ylabel='Bulk direct gap',title='Bulk gap closing')
    out.data('qwz_chern_mass_scan',['m','chern_N31','chern_N51','analytic_bulk_gap'],rows)
    out.data('qwz_lower_band_berry_curvature',['kx','ky','curvature'],zip(kx.ravel(),ky.ravel(),curvature.ravel()))
    out.data('qwz_strip_spectrum_edge_weight',['kx','level','energy','edge_weight'],striprows)
    out.figure('qwz_chern_curvature_strip_edge_spectrum',fig)

@case('haldane_chern','Haldane：谷质量与拓扑相图','35-chern-models','蜂窝周期胞规范的 2×2 Bloch 本征态；数值链变量 Chern 与谷质量相界比较。','t1=1、t2=0.15；φ=π/2 时扫描子格势 M；C 网格 39 与 63，均为 3 的倍数以包含 K 点。','左图是谷质量给出的相图，标记是独立本征态计算；右图比较质量变号、直接隙闭合与数值 Chern 的改变。','相图颜色来自解析谷质量判据，标记和右图离散点才是数值 Chern；d0 在 φ=π/2 为零，符号由本教程明确的次近邻方向与 Berry 约定固定。')
def haldane_chern(out):
    fig,ax=plt.subplots(1,2,figsize=(11.8,4.8),layout='constrained');t2=.15;crit=3*np.sqrt(3)*t2
    phis=np.linspace(-np.pi,np.pi,241);masses=np.linspace(-1.4,1.4,241);P,MM=np.meshgrid(phis,masses,indexing='xy')
    phase=(np.sign(MM-crit*np.sin(P))-np.sign(MM+crit*np.sin(P)))/2
    valid=(abs(MM-crit*np.sin(P))>1e-9)&(abs(MM+crit*np.sin(P))>1e-9)
    phase=np.where(valid,phase,np.nan)
    image=ax[0].pcolormesh(phis,masses,phase,cmap='RdBu_r',vmin=-1,vmax=1,shading='auto',rasterized=True)
    ax[0].plot(phis,crit*np.sin(phis),'k--',lw=1);ax[0].plot(phis,-crit*np.sin(phis),'k--',lw=1)
    checks=[]
    for phi in (-np.pi/2,np.pi/2):
        for mass in (-1.,0.,1.):
            c=M.haldane_chern(mass,39,t2,phi);checks.append([mass,phi,c]);ax[0].scatter(phi,mass,c='white',s=100,edgecolors='black');ax[0].text(phi+.1,mass,f'{int(np.rint(c))}',fontsize=10)
    ax[0].set(xlabel='Next-neighbor phase phi',ylabel='Sublattice potential M',title='Valley-mass phase diagram');fig.colorbar(image,ax=ax[0],ticks=[-1,0,1],label='Lower-band Chern',shrink=.8)
    rows=[]
    for mass in np.linspace(-1.3,1.3,53):
        c39=M.haldane_chern(float(mass),39);c63=M.haldane_chern(float(mass),63);assert abs(c39-c63)<1e-10
        gap=2*min(abs(mass+crit),abs(mass-crit));rows.append([mass,c39,c63,gap]);ax[1].plot(mass,c63,'o',color=COLORS[0],ms=3)
    ax[1].set(xlabel='Sublattice potential M',ylabel='Numerical Chern number',title='Mass scan at phi = pi/2',yticks=[-1,0,1])
    other=ax[1].twinx();other.plot([r[0] for r in rows],[r[3] for r in rows],color=COLORS[1],ls='--');other.set_ylabel('Dirac-point direct gap',color=COLORS[1]);other.grid(False)
    for m in (-crit,crit):ax[1].axvline(m,color='#66717f',ls=':')
    out.data('haldane_chern_sublattice_mass',['M','chern_N39','chern_N63','dirac_point_gap'],rows)
    out.data('haldane_chern_phase_checks',['M','phi','numerical_chern'],checks)
    out.data('haldane_valley_mass_phase_map',['phi','M','analytic_chern'],((p,m,float(c) if np.isfinite(c) else '') for p,m,c in zip(P[::4,::4].ravel(),MM[::4,::4].ravel(),phase[::4,::4].ravel())))
    out.figure('haldane_valley_mass_chern_phase_diagram',fig)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--case',default='all',choices=['all',*CASES]);parser.add_argument('--output',default='simulations/results/20261202_classic_lattice_models');args=parser.parse_args()
    directory=(ROOT/args.output).resolve()
    if not directory.is_relative_to(ROOT/'simulations'):
        raise SystemExit('Keep teaching outputs inside simulations/.')
    manifest_path=ROOT/'simulations/catalog.json'
    catalog=json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {'cases':[]}
    existing={c['key']:c for c in catalog['cases']}
    for key,entry in CASES.items():
        if args.case not in ('all',key):continue
        print(f'Running {key} ...',flush=True);started=time.perf_counter();out=Output(directory);entry['run'](out)
        record={k:v for k,v in entry.items() if k!='run'};record['figures']=out.figure_files;record['data']=out.data_files;record['command']=f'python simulations/run.py --case {key}'
        existing[key]=record
        catalog={'reference_date':'2026-12-02','units':'Dimensionless; J or t and k_B are set to 1 unless noted.','software':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__},'cases':[existing[k] for k in CASES if k in existing]}
        text=json.dumps(catalog,ensure_ascii=False,indent=2)+'\n'
        manifest_path.write_text(text,encoding='utf-8');(directory/'lattice_models_run_manifest.json').write_text(text,encoding='utf-8')
        print(f'  Saved {len(out.figure_files)//2} figure(s), {len(out.data_files)} data table(s) in {time.perf_counter()-started:.1f}s',flush=True)
    print(f'Catalog: {manifest_path}',flush=True)

if __name__=='__main__':main()
