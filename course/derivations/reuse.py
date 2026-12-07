"""Earlier results are inputs; local applications keep only the new reasoning."""

def prior(target,result,conditions,equation):
    return dict(target=target,result=result,conditions=conditions,equation=equation)

PRIOR_RESULTS={
 ('05-reciprocal','interference'):[
  prior('01-math/fourier','有限等距相位和是几何级数。','等距点与同一相位约定；此处把 k−k′ 换为散射波矢 q。',r'\sum_{j=0}^{N-1}z^j=(1-z^N)/(1-z)'),
 ],
 ('06-vibrations','mono'):[
  prior('04-crystals/binding','稳定平衡点附近，势能首个非零修正为二次项。','只保留小位移；对链上的每一条键使用位移差。',r'V(r_0+u)-V(r_0)\simeq Ku^2/2'),
  prior('01-math/fourier','周期链的平面波是归一的完整基。','N 点周期边界，保留与正文一致的 a。',r'u_j=N^{-1/2}\sum_k u_ke^{ikja},\quad k_m=2\pi m/(Na),\quad\sum_j e^{i(k-k^\prime)ja}=N\delta_{k,k^\prime}'),
 ],
 ('07-phonons','quantize'):[
  prior('02-quantum/oscillator','一个独立正常模的能级与升降算符形式已经求得。','先对稳定谐矩阵做正常模分解，零频平移单独处理。',r'H_\nu=\hbar\omega_\nu(b_\nu^\dagger b_\nu+1/2)'),
  prior('03-statistics/occupation','非守恒平衡 Bose 激发取 μ=0。','正常模之间在谐近似下独立。',r'n_B(\hbar\omega)=(e^{\beta\hbar\omega}-1)^{-1}'),
 ],
 ('07-phonons','debye'):[
  prior('01-math/integral','每个 k 态的体积已由周期边界计数确定。','三维连续近似，每条声学极化分别计数。',r'\sum_{\mathbf k}\longrightarrow V(2\pi)^{-3}\int d^3k'),
  prior('07-phonons/quantize','热能是各正常模的 Bose 平均。','频率在谐模型中不显式依赖温度。',r'U_{\rm th}=\int d\omega\,D(\omega)\hbar\omega n_B'),
 ],
 ('07-phonons','limits'):[
  prior('07-phonons/debye','三维线性声学谱的低温热容系数已经求出。','T≪ΘD；此处只将声子项写成 βphT³。',r'C_{\rm ph}=\beta_{\rm ph}T^3,\quad\beta_{\rm ph}=12\pi^4Nk_B/(5\Theta_D^3)'),
 ],
 ('08-fermi-gas','count'):[
  prior('01-math/integral','周期边界给出 k 空间的计数因子。','三维，每个 k 还要另乘两种自旋。',r'\sum_{\mathbf k}\to V(2\pi)^{-3}\int d^3k'),
  prior('02-quantum/oscillator','自由粒子的抛物色散已经由动能算符作用于平面波求出。','本节假设无晶格与相互作用修正。',r'\varepsilon=\hbar^2k^2/(2m)'),
 ],
 ('08-fermi-gas','sommerfeld'):[
  prior('03-statistics/thermal','粒子数与内能可写成 DOS 加权积分。','独立模式，DOS 的归一化必须一致。',r'N=\int Df\,d\varepsilon,\quad U=\int\varepsilon Df\,d\varepsilon'),
 ],
 ('09-bloch','gap'):[
  prior('02-quantum/mixing','厄米二态矩阵的本征值与简并点劈裂已求出。','两平面波截断有效；代入 E₁=εk、E₂=εk−G、v=VG。',r'E_\pm=\frac{E_1+E_2}{2}\pm\sqrt{[(E_1-E_2)/2]^2+|v|^2}'),
  prior('05-reciprocal/bragg','Bragg 平面上两条自由粒子能量相等。','同一倒格矢 G，弱周期势近似。',r'|\mathbf k|^2=|\mathbf k-\mathbf G|^2\quad\Longleftrightarrow\quad\mathbf k\cdot\mathbf G=G^2/2'),
 ],
 ('10-tight-binding','projection'):[
  prior('01-math/fourier','离散 Fourier 基的归一化和正交性已证明。','正交局域轨道、周期边界；此处只变换跃迁矩阵。',r'|k\rangle=N^{-1/2}\sum_j e^{ikja}|j\rangle,\quad\langle k^\prime|k\rangle=\delta_{k,k^\prime}'),
 ],
 ('11-semiconductors','holes'):[
  prior('10-tight-binding/mass','孤立带的速度由能量梯度给出，带边质量来自曲率。','本节沿用缓变波包近似；对完整周期 BZ 积分。',r'\mathbf v=\hbar^{-1}\nabla_kE,\quad(m^{*-1})_{ij}=\hbar^{-2}\partial_{k_i}\partial_{k_j}E'),
 ],
 ('11-semiconductors','carriers'):[
  prior('03-statistics/occupation','Fermi 分布在 ε−μ≫kBT 时退化为 Boltzmann 因子。','导带与价带缺占据均须非简并，且用相应带边质量。',r'f\simeq e^{-(\varepsilon-\mu)/(k_BT)}'),
  prior('01-math/integral','三维态求和可换成动量积分。','简并 g 需独立计入，不能重复算自旋。',r'\sum_{\mathbf k}\longrightarrow\frac V{(2\pi)^3}\int d^3k'),
 ],
 ('11-semiconductors','doping'):[
  prior('11-semiconductors/carriers','质量作用定律消去了化学势。','局域热平衡、非简并载流子；完全电离另作本节近似。',r'np=n_i^2,\quad n_i=\sqrt{N_CN_V}e^{-E_g/(2k_BT)}'),
 ],
 ('12-transport','boltzmann'):[
  prior('10-tight-binding/mass','群速度和带内受力改变 k 的关系已经建立。','孤立带、缓变外场，当前忽略 Berry 修正。',r'\dot{\mathbf r}=\hbar^{-1}\nabla_k\varepsilon,\quad\hbar\dot{\mathbf k}=\mathbf F'),
 ],
 ('12-transport','hall'):[
  prior('12-transport/drude','稳态电流由电子平均速度给出。','单种电子、同一 τ 和抛物带模型。',r'\mathbf j=-ne\mathbf v'),
  prior('08-fermi-gas/sommerfeld','光滑能量权重的低温积分可以按热窗展开。','输运谱在 kBT 内光滑；本节把 φ 换为输运权重，并对 μ 求导得到 −f′ 热窗。',r'\int_0^\infty\phi(\varepsilon)f\,d\varepsilon=\int_0^\mu\phi(\varepsilon)d\varepsilon+\frac{\pi^2}{6}(k_BT)^2\phi^\prime(\mu)+O(T^4)'),
 ],
 ('13-second-quantization','fock'):[
  prior('02-quantum/spin','相同完整单粒子态的费米双占据被反对称性排除。','模标签必须包括自旋和轨道。',r'\Psi_{ab}(1,2)=\frac{\phi_a(1)\phi_b(2)-\phi_b(1)\phi_a(2)}{\sqrt2},\quad a=b\Rightarrow\Psi_{aa}=0'),
 ],
 ('13-second-quantization','operators'):[
  prior('13-second-quantization/fock','产生、湮灭算符的代数和占据数定义已经建立。','选定并固定同一套正交单粒子模。',r'\{c_i,c_j^\dagger\}=\delta_{ij},\quad\{c_i,c_j\}=0,\quad n_i=c_i^\dagger c_i,\quad n_i^2=n_i'),
  prior('10-tight-binding/projection','局域投影的单粒子矩阵元为 hij=⟨i|H|j⟩。','此处把同一个矩阵写成 Fock 空间算符，并非另造跃迁参数。',r'h_{ij}=\langle i|H|j\rangle,\quad H=\sum_{ij}h_{ij}|i\rangle\langle j|'),
 ],
 ('14-interactions','exchange'):[
  prior('02-quantum/mixing','高能中间态导致低能态的二阶位移。','U≫t，分母为 −U；仍需本节计算实际 singlet 耦合矩阵元。',r'\delta E_l\simeq |v|^2/(E_l-E_h)'),
 ],
 ('15-magnetism','moments'):[
  prior('03-statistics/canonical','两态的平衡权重由正则配分函数给出。','本节新增独立磁矩模型，能量为 ∓μB。',r'P_s=e^{-\beta E_s}/Z,\quad Z=\sum_s e^{-\beta E_s},\quad\beta=1/(k_BT)'),
 ],
 ('15-magnetism','pauli'):[
  prior('08-fermi-gas/count','T=0 电子填满到 EF，D(EF) 对两种自旋总计。','弱场与光滑 DOS，Zeeman 能远小于费米能；每种自旋的 DOS 为 D/2。',r'N=\int_0^{E_F}D(\varepsilon)d\varepsilon,\quad \frac{D(\varepsilon)}V=\frac1{2\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2}\sqrt\varepsilon'),
 ],
 ('16-phase-transitions','correlation'):[
  prior('16-phase-transitions/landau','无序相均匀自由能的二次曲率为 a>0。','现在只增加最小的缓变梯度项，并在 Gaussian 近似下求响应。',r'f=f_0+\tfrac12am^2+\tfrac14bm^4-hm,\quad f^{\prime\prime}(0)=a>0'),
  prior('01-math/fourier','空间导数在 Fourier 基中变成动量乘子。','周期或无穷空间，边界项按相应条件处理。',r'\nabla^2\longrightarrow-q^2'),
 ],
 ('17-superconductivity','bcs'):[
  prior('02-quantum/mixing','二态厄米矩阵的能量可直接代入通式。','先由配对平均场构造 Nambu 块；固定 Δ 实数，取 E₁=ξ、E₂=−ξ、v=−Δ。',r'E_\pm=\frac{E_1+E_2}{2}\pm\sqrt{[(E_1-E_2)/2]^2+|v|^2},\quad E_\pm=\pm\sqrt{\xi^2+|\Delta|^2}'),
  prior('03-statistics/occupation','独立费米模式的热平均由 Fermi 分布给出。','先在二次矩阵的能量基中使用 f(±E)，再变回 Nambu 基底。',r'f(E)=1/(e^{\beta E}+1),\quad f(-E)-f(E)=\tanh(\beta E/2)'),
 ],
 ('17-superconductivity','gl'):[
  prior('16-phase-transitions/landau','自由能按序参量展开后，要用变分与曲率检查平衡解。','GL 额外采用带电复场和规范协变梯度；这些新增模型假设在本单元明示。',r'f=f_0+\tfrac12am^2+\tfrac14bm^4-hm,\quad \partial_m f=am+bm^3-h=0,\quad \partial_m^2f=a+3bm^2'),
  prior('17-superconductivity/london','电磁穿透深度已由超流电流和 Maxwell 方程推出。','均匀密度、无涡旋区域。',r'\lambda^2=m^*/(\mu_0q^2|\psi|^2)'),
 ],
 ('17-superconductivity','interface'):[
  prior('17-superconductivity/gl','GL 泛函与 ξ、λ 的定义已给出。','仅使用同一单分量局域 GL 模型，不能移用于任意多组分超导；这里重列界面计算直接使用的泛函与长度定义。',r'\begin{gathered}F=\int d^3r\left[\alpha|\psi|^2+\tfrac\beta2|\psi|^4+\tfrac1{2m^*}|(-i\hbar\nabla-q\mathbf A)\psi|^2+\tfrac{B^2}{2\mu_0}\right]\\[0.5em]\xi^2=\frac{\hbar^2}{2m^*|\alpha|},\qquad\lambda^2=\frac{m^*}{\mu_0q^2|\psi|^2},\qquad\kappa=\lambda/\xi\end{gathered}'),
 ],
 ('17-superconductivity','phase'):[
  prior('17-superconductivity/london','超流电流与规范不变相位梯度的关系已推得。','环路须在无超流深处；有限穿透时须保留电流项，量子化对象是磁通子。',r'\mathbf j=q|\psi|^2(\hbar\nabla\theta-q\mathbf A)/m^*'),
 ],
 ('18-response','spectral'):[
  prior('02-quantum/postulates','时间无关本征模的振幅随 e⁻ⁱEt/ℏ 演化。','先计算无相互作用单模的推迟函数，将本征能量记为 ξ。',r'c_n(t)=c_n(0)e^{-iE_nt/\hbar}'),
  prior('14-interactions/quasiparticle','复极点半宽 Γ 对应占据寿命 ℏ/(2Γ)。','单个长寿准粒子峰；本节另计算频域线型与 FWHM。',r'\tau=\hbar/(2\Gamma)'),
 ],
 ('20-topology','ssh'):[
  prior('10-tight-binding/projection','周期跃迁可按胞 Fourier 变换；多轨道留下胞内矩阵。','固定两轨道晶胞与键方向，t₁、t₂ 取实正。',r'H_{\alpha\beta}(k)=\sum_R h_{0\alpha,R\beta}e^{ikR},\quad \det[H(k)-E_n(k)I]=0'),
  prior('02-quantum/mixing','二态矩阵的谱只依赖对角失谐和非对角模。','两对角均为零，v=t₁+t₂e⁻ⁱka；拓扑相位仍需本节另算。',r'E_\pm=\pm|v|'),
 ],
 ('20-topology','landaulevels'):[
  prior('02-quantum/oscillator','一维谐振子谱已完整推出。','先由最小耦合完成平方，识别 ωc 与振子中心，再调用该结果。',r'E_n=\hbar\omega(n+1/2)'),
 ],
 ('20-topology','hall'):[
  prior('20-topology/berry','绝热几何相位和二维曲率积分的整数已建立。','完全填满的孤立能带、同一 Berry 约定；本节计算其如何进入电流。',r'\gamma=\int\mathbf A\cdot d\mathbf k,\quad\int_{\rm BZ}\Omega\,d^2k=2\pi C'),
 ],
 ('21-low-dimensional','phasefluctuation'):[
  prior('16-phase-transitions/correlation','Gaussian 二次核的热涨落由 kBT 除以该核给出。','在下式中将 m 换为相位 θ、a 取零、κ 换为刚度 ρs；采用二维核 ρsq²，并排除自由涡旋。',r'\langle m_qm_{-q}\rangle_c=\frac{k_BT}{a+\kappa q^2}'),
 ],
 ('21-low-dimensional','vortex'):[
  prior('21-low-dimensional/phasefluctuation','平滑相位自由能和幂律指数已经建立。','涡芯以 cutoff 单独处理；此处增加整数绕行的构型。',r'F=\frac{\rho_s}{2}\int d^2r(\nabla\theta)^2,\quad\eta=k_BT/(2\pi\rho_s)'),
 ],
 ('23-experiments','activation'):[
  prior('11-semiconductors/carriers','本征浓度的主指数含 Eg/(2kBT)。','迁移率和前因子的温变须另检查，不能只凭斜率识别任意能隙。',r'n_i=\sqrt{N_CN_V}e^{-E_g/(2k_BT)}'),
 ],
 ('24-projects','phononproject'):[
  prior('06-vibrations/mono','一维链的长波声速已由色散展开得到。','这里只用作可解入口；三维项目必须重新计数模式。',r'c_s=a\sqrt{K/M}'),
  prior('07-phonons/debye','三维 Debye 低温积分及系数已求得。','三维线性声学支，T≪ΘD。',r'\int_0^\infty\frac{x^4e^x}{(e^x-1)^2}dx=\frac{4\pi^4}{15},\quad C_V=\frac{12\pi^4}{5}Nk_B(T/\Theta_D)^3'),
 ],
 ('24-projects','bandproject'):[
  prior('10-tight-binding/mass','局部速度和曲率可由色散求导。','导电判断还需填充与散射，不能从曲率单独推出。',r'v_i=\hbar^{-1}\partial_{k_i}E,\quad(m^{*-1})_{ij}=\hbar^{-2}\partial_{k_i}\partial_{k_j}E'),
  prior('20-topology/ssh','交换 SSH 两键保留体谱，却可改变固定胞的绕数。','必须同时固定晶胞与物理切口。',r'E_\pm=\pm\sqrt{t_1^2+t_2^2+2t_1t_2\cos ka},\quad\nu=\begin{cases}1&t_2>t_1,\\0&t_1>t_2.\end{cases}'),
 ],
 ('24-projects','sshscan'):[
  prior('20-topology/ssh','SSH 在 t₂>t₁、无交错势时有非零绕数和有限体隙。','此处新增开边界零模递推及两端重叠估计；仅凭体谱还不能读出有限链劈裂。',r'\nu=1\quad(t_2>t_1>0),\qquad\Delta_{\rm bulk}=2|t_2-t_1|'),
 ],
 ('25-ising-transfer','thermo'):[
  prior('03-statistics/canonical','平均能量来自对 lnZ 求 β 导数。','保持 J、h 与 L 不随温度改变。',r'U=-\partial_\beta\ln Z'),
  prior('25-ising-transfer/transfer','无限链 lnZ/L 趋于 lnλ+。','先取 L→∞，有限环则保留两个本征值。',r'Z_L=\lambda_+^L+\lambda_-^L,\quad\lim_{L\to\infty}L^{-1}\ln Z_L=\ln\lambda_+'),
 ],
 ('25-ising-transfer','correlation'):[
  prior('25-ising-transfer/transfer','闭环配分函数是转移矩阵幂的迹。','h=0，插入自旋矩阵时沿用同一基底与边界。',r'Z_L=\operatorname{Tr}T^L=\lambda_+^L+\lambda_-^L,\quad T_{ss^\prime}=e^{\beta[Jss^\prime+h(s+s^\prime)/2]}'),
 ],
 ('26-transverse-ising','spectrum'):[
  prior('02-quantum/mixing','两 Pauli 分量的二态谱由系数平方和决定。','本节应先由实际 JW 费米 Hamiltonian 计算这两个系数，并保留宇称边界；在通式中取 E₂=−E₁。',r'E_\pm=\frac{E_1+E_2}{2}\pm\sqrt{[(E_1-E_2)/2]^2+|v|^2}'),
 ],
 ('27-spin-chains','twospins'):[
  prior('15-magnetism/moments','正号 Heisenberg 交换中 singlet 低于 triplet。','这里补总自旋平方的算符推理，S=σ/2，ℏ=1。',r'E_s=-3J/4,\quad E_t=J/4\qquad(H=J\mathbf S_1\cdot\mathbf S_2,\ J>0)'),
 ],
 ('27-spin-chains','free'):[
  prior('26-transverse-ising/jw','JW 字符串使近邻自旋交换映成费米项。','下式保留上一章 τᶻ=1−2n 的约定；本章改为 n=Sz+1/2，须重新算跃迁、配对系数，不能照搬上一章系数。',r'c_j=P_{<j}\tau_j^+,\quad P_{<j}=\prod_{\ell<j}(1-2n_\ell),\quad\tau_j^x\tau_{j+1}^x=(c_j^\dagger-c_j)(c_{j+1}^\dagger+c_{j+1})'),
  prior('02-quantum/mixing','二次 Nambu 块可直接使用二态谱通式。','只对 XX/XY 的二次模型适用；XXZ 的密度相互作用不能这样处理。',r'E_\pm=\frac{E_1+E_2}{2}\pm\sqrt{[(E_1-E_2)/2]^2+|v|^2}'),
 ],
 ('28-ssh-boundaries','zero'):[
  prior('20-topology/ssh','SSH 两轨道键连接和手征对称性已建立。','固定从 A₁ 到 BN 的切口；本节只需解开放边界的零能方程。',r'H(k)=\begin{pmatrix}0&t_1+t_2e^{-ika}\\t_1+t_2e^{ika}&0\end{pmatrix},\quad\sigma_zH\sigma_z=-H'),
  prior('24-projects/sshscan','相邻胞的零模幅度比和指数包络已从零能方程求得。','仍取相同胞切口、零交错势及 t₂>t₁>0；本节新增归一化与有限链前因子。',r'\psi_{n+1,A}/\psi_{n,A}=-t_1/t_2'),
 ],
 ('28-ssh-boundaries','ricemele'):[
  prior('20-topology/ssh','无交错势 SSH 的平方能量已知。','新增 δσz 后与原两分量反对易，保留同一胞和跃迁约定。',r'E_0^2=|t_1+t_2e^{ik}|^2'),
 ],
 ('29-kitaev-chain','bdg'):[
  prior('13-second-quantization/fock','两个费米产生算符交换带负号。','无自旋配对矩阵因此只保留反对称部分。',r'c_i^\dagger c_j^\dagger=-c_j^\dagger c_i^\dagger,\quad \{c_i,c_j^\dagger\}=\delta_{ij}'),
  prior('27-spin-chains/free','奇配对项和正常项的二次 Nambu 谱已知求法。','下式重列 XY 谱；本节先计算 ξk=−μ−2tcosk 与奇配对幅度 2Δsink，再代入相同的平方和结构。',r'\epsilon_k=\sqrt{(J\cos k-h)^2+(J\gamma\sin k)^2}'),
 ],
 ('30-hubbard-chain','dimer'):[
  prior('02-quantum/mixing','厄米二态矩阵可直接用通式对角化。','先构造 singlet 块，再代入 E₁=0、E₂=U、v=−2t。',r'E_\pm=\frac{E_1+E_2}{2}\pm\sqrt{[(E_1-E_2)/2]^2+|v|^2}'),
  prior('14-interactions/exchange','已在固定 Fock 顺序下定义 |S⟩、|D+⟩，逐项算出其跃迁矩阵元 −2t；强耦合交换首项为 4t²/U。','该矩阵元可直接用于精确二聚体；只有用 4t²/U 作渐近核对时才要求 U≫t。',r'\langle D_+|H_t|S\rangle=-2t,\quad J_{\rm ex}\simeq4t^2/U'),
 ],
 ('31-square-lattice','band'):[
  prior('10-tight-binding/projection','一对反向最近邻跃迁在 Fourier 后给 −2tcoska。','二维需分别累计 x、y 键和新增对角键，不能重复计数。',r'E(k)=\varepsilon_0-t(e^{ika}+e^{-ika})=\varepsilon_0-2t\cos ka'),
  prior('10-tight-binding/mass','速度与质量来自已知能量的一、二阶导数。','只在相应极值附近解释常有效质量。',r'v_i=\hbar^{-1}\partial_{k_i}E,\quad(m^{*-1})_{ij}=\hbar^{-2}\partial_{k_i}\partial_{k_j}E'),
 ],
 ('32-honeycomb-graphene','bonds'):[
  prior('10-tight-binding/projection','多轨道单粒子模型在每个 k 留下胞内矩阵。','蜂窝采用两子格及三条实际键，基底位置相位须一致。',r'H_{\alpha\beta}(k)=\sum_R h_{0\alpha,R\beta}e^{ikR},\quad\det[H(k)-E_n(k)I]=0'),
  prior('02-quantum/mixing','二态谱通式可以直接用于 ±M 对角的矩阵。','必须先从三条键算出 f(k)，再代入 E₁=M、E₂=−M、v=−tf。',r'E_\pm=\frac{E_1+E_2}{2}\pm\sqrt{[(E_1-E_2)/2]^2+|v|^2}'),
 ],
 ('32-honeycomb-graphene','valleys'):[
  prior('20-topology/berry','下带两态曲率已由联络和投影算符推得。','局部 Dirac 模型只用于一个谷；两谷都须有隙，并与完整晶格相匹配。',r'\Omega_-=\mathbf d\cdot(\partial_x\mathbf d\times\partial_y\mathbf d)/(2|\mathbf d|^3)'),
 ],
 ('33-ising-monte-carlo','statistics'):[
  prior('03-statistics/canonical','正则热容等于总能量方差除以 kBT²。','采样须已平衡；改用每点能量 e=H/N 时要把 N² 的因子还原。',r'C_V=\operatorname{Var}(H)/(k_BT^2)'),
 ],
 ('34-xy-bkt','gradient'):[
  prior('21-low-dimensional/phasefluctuation','连续相位刚度模型已用于计算长波关联。','本节从离散余弦模型给出该形式的来源，而非重新证明 Gaussian 积分。',r'F=\frac{\rho_s}{2}\int d^2r(\nabla\theta)^2,\quad\langle\theta_q\theta_{-q}\rangle=\frac{k_BT}{\rho_s q^2}'),
 ],
 ('34-xy-bkt','energy'):[
  prior('21-low-dimensional/vortex','单涡旋能量、位置熵及其 cutoff 约定已推出。','在本章指定构型中只解释积分变量、绕数 q 和有限边界修正。',r'E_v-E_{\rm core}=\pi\rho_s q^2\ln(L/a),\quad S_v=2k_B\ln(L/a)'),
 ],
 ('34-xy-bkt','rg'):[
  prior('21-low-dimensional/vortex','能熵竞争给出 ρs(Tc⁻)=2kBTc/π 的机制。','这里增加涡旋偶极屏蔽的 RG 依据，使用长程重整化刚度。',r'F_v=E_{\rm core}+(\pi\rho_s-2k_BT)\ln(L/a),\quad\rho_s(T_c^-)=2k_BT_c/\pi'),
 ],
 ('35-chern-models','curvature'):[
  prior('20-topology/berry','两带下带的曲率通式及 Chern 面积分已推得。','下带有隙，保持 A=i⟨u|∂u⟩ 的符号；本节只需算当前 d 的导数。',r'\Omega_-=\frac{\mathbf d\cdot(\partial_x\mathbf d\times\partial_y\mathbf d)}{2|\mathbf d|^3},\quad C=\frac1{2\pi}\int_{\rm BZ}\Omega_-\,d^2k'),
 ],
 ('35-chern-models','links'):[
  prior('20-topology/berry','本征向量相位改变使 A→A−∇χ，闭环相位规范不变。','离散算法必须另检查非零内积和网格分辨率；保持本书 A=i⟨u|∇u⟩ 的约定。',r'|u^\prime\rangle=e^{i\chi}|u\rangle,\quad\mathbf A^\prime=\mathbf A-\nabla\chi,\quad C=\frac1{2\pi}\int_{\rm BZ}\Omega_{xy}\,d^2k'),
 ],
 ('35-chern-models','haldane'):[
  prior('32-honeycomb-graphene/valleys','两谷手征相反，谷质量的符号决定两半整数贡献如何相加。','使用相同谷标签和键方向；本节新增任务是实际算 Haldane 质量。',r'C=\tfrac12[\operatorname{sgn}m_{K^\prime}-\operatorname{sgn}m_K]'),
 ],
 ('35-chern-models','edge'):[
  prior('35-chern-models/curvature','QWZ 的有隙体相、闭隙点与两带系数已经确定。','本节在相同跃迁约定下做 y 开边界，并另外采用局部 Dirac 近似解释质量变号界面；k 以晶格常数的倒数为单位，m=−2、0、2 时闭隙。',r'\mathbf d=(\sin k_x,\sin k_y,m+\cos k_x+\cos k_y),\quad C=\begin{cases}1&-2<m<0,\\-1&0<m<2,\\0&|m|>2.\end{cases}'),
 ],
}

# Every repeated occurrence gets a specific application, not another copy of
# all steps. Keys are (chapter, section number or "example", derivation key).
APPLICATIONS={
 ('00-orientation',2,'question'):'这里沿用前文“自由度—模型—观测量”的建模顺序，把问题落实为边界、能标、可计算量与近似范围。',
 ('00-orientation',3,'question'):'学习路线沿用前文的建模检查：读完后能说明模型前提，再用习题和交互图解核对其结果。',
 ('00-orientation','example','scales'):'把算例温度代入前文 kBT 的换算，再计算 E/(kBT)；无量纲比值才可放进 Boltzmann 指数。',
 ('01-math',2,'fourier'):'本式就是前文几何级数在两个允许波矢上的结果；相同波矢和为 N，不同波矢和为零。',
 ('01-math','example','eigen'):'把本例矩阵的对角元与耦合代入前文二阶本征方程，再将本征向量归一化并代回检查。',
 ('02-quantum','example','mixing'):'将本例 E₁、E₂、v 代入已得二态通式；失谐为零时直接使用间隙 2|v|，不再重解行列式。',
 ('03-statistics','example','thermal'):'将温度写成 x=Δ/(kBT)，代入已求出的两能级热容；低温与高温趋零是同一个表达式的两个极限。',
 ('04-crystals',2,'counting'):'沿用原胞与共享计数定义：角点、面心、体心各按实际共享数计入。每胞点数与最近邻数分开计算。',
 ('04-crystals','example','counting'):'本例直接用前文 FCC 最近邻位移的长度和排列计数：两个非零分量各为 ±a/2，得到 a/√2 与 12 个邻居。',
 ('05-reciprocal',3,'bragg'):'这里使用前文 k 与 k−G 等能的条件 k·G=G²/2，把 Bragg 平面解释为倒格点的垂直平分面。',
 ('05-reciprocal','example','interference'):'将两原子位置 0、a/2 代入已得结构因子；q=2πh/a 使相对相位为 (−1)ʰ，所以奇 h 相消。',
 ('06-vibrations',1,'mono'):'本节沿用上一小节的谐链运动方程，只需代入平面波并用 eⁱᵏᵃ+e⁻ⁱᵏᵃ−2=−4sin²(ka/2)，不必重新展开势能。',
 ('06-vibrations','example','mono'):'直接把 a、K、M 代入 cₛ=a√(K/M)；最大角频率为 2√(K/M)，普通频率再除 2π。',
 ('07-phonons',1,'quantize'):'将已经得到的逐模平均能量 ℏωnB 按 DOS 定义求和转积分；零点项与温度无关，不进入谐近似热容。',
 ('07-phonons',2,'debye'):'沿用上一式的 Debye 热容积分；T≪ΘD 时上限可延至无穷，代入已算出的积分 4π⁴/15 即得 T³ 系数。',
 ('07-phonons','example','limits'):'将已得电子 γT 与声子 βphT³ 相加再除 T；于是 C/T 对 T² 的截距为 γ、斜率为 βph。',
 ('08-fermi-gas',1,'count'):'沿用前文费米球累计态数，改以 ε 为自变量求导得到 DOS；自旋二重简并仍只计一次。',
 ('08-fermi-gas',2,'count'):'用已定义的 TF=EF/kB 比较 T/TF；若该比值很小，只有费米面附近约 kBT 的窗口显著重排。',
 ('08-fermi-gas','example','count'):'把算例密度代入 kF=(3π²n)¹⁄³，再依次求 EF、TF、vF；不能把 vF 当成净漂移速度。',
 ('09-bloch',2,'translation'):'沿用 k 与 k+G 具有相同平移本征值的结论。折叠时保留能带编号，态的总数并没有减少。',
 ('09-bloch',3,'translation'):'这里直接检查 Bloch 证明的前提 [H,TR]=0。无序破坏该条件时，不能继续使用严格的单粒子 Bloch 标签。',
 ('09-bloch','example','gap'):'在 Bragg 简并点使用已得 Δgap=2|VG|，将势的 Fourier 分量代入即可，不能把 |VG| 本身当带隙。',
 ('10-tight-binding',1,'projection'):'将正文的归一 Fourier 态代入已定义的最近邻矩阵，左右跃迁各给一个 e±ika，合并成 −2tcoska。',
 ('10-tight-binding',3,'projection'):'沿用同一 Fourier 投影方法，只把轨道标签保留下来；每个 k 需解胞内矩阵，而不是重新计数整条链。',
 ('10-tight-binding','example','mass'):'把本例 t、a 代入前文 m*=ℏ²/(2ta²)，先统一 eV 与 SI 单位；该质量只适用于带底抛物区。',
 ('11-semiconductors',1,'holes'):'使用前文带边曲率与缺占据的定义，把价带顶电子的负曲率改记为空穴的正激发能和正质量。',
 ('11-semiconductors','example','carriers'):'使用已求出的 ni 指数因子比较两个温度；若忽略 NC、NV 的 T³⁄² 前因子，必须保留这一近似说明。',
 ('12-transport',2,'drude'):'这里沿用 ℓmfp≈vFτ，把“碰撞时间”换成传播长度；有限电阻仍取决于使电流衰减的散射机制。',
 ('12-transport','example','drude'):'将算例 n、τ、m 代入已经求出的 σ₀=ne²τ/m，检查单位为 S/m；不重新求解速度微分方程。',
 ('13-second-quantization',1,'fock'):'算符交换代数沿用前文的粒子统计输入；将其用于同一模，利用 c²=0 与 cc†=1−c†c 就得到 n²=n。',
 ('13-second-quantization',3,'operators'):'这里取前文四算符两体势的同轨道矩阵元 U；同自旋项被 Pauli 排除，两种异自旋次序消去 1/2 的重复计数。',
 ('13-second-quantization','example','fock'):'直接列举同格点两种自旋模的 0/1 占据组合，共四态；只有同时占据上下自旋时才付出 U。',
 ('14-interactions',3,'exchange'):'沿用前文已计算的 singlet 二阶降能与 triplet 零修正，其能差就是反铁磁交换 Jex=4t²/U。',
 ('14-interactions','example','exchange'):'将给定 t、U 代入 Jex=4t²/U，再除 kB 得温度能标；这一步仍要求 U≫t。',
 ('15-magnetism',1,'moments'):'直接按前文模型的正负号比较单键能量：−Jsisj 的正 J 偏好同向，+J Si·Sj 的正 J 偏好 singlet。',
 ('15-magnetism','example','meanfield'):'将一维配位数 z=2 代入已得平均场 Tc；其有限值说明该近似漏掉长程涨落，不构成一维真实相变的证明。',
 ('16-phase-transitions',1,'landau'):'沿用刚引入的自由能多项式，只做一阶求导与二阶稳定性检查；驻点方程本身并不保证是极小值。',
 ('16-phase-transitions','example','landau'):'把算例 a、b 代入 m²=−a/b 与 Δf=−a²/(4b)，再用曲率确认两非零解稳定。',
 ('17-superconductivity','example','bcs'):'只在弱耦合各向同性 s 波前提下使用已得 Δ₀/(kBTc)=πe⁻ᵞ；将 Tc 代入并区分 Δ₀ 与破对门槛 2Δ₀。',
 ('17-superconductivity','example','phase'):'将本例直流电压代入前文相位演化关系，频率为相位角速度除以 2π，即 fJ=2eV/h。',
 ('18-response',1,'kubo'):'这里引用前文由对易子谱表示得到的涨落耗散关系；使用时保持同一个 Fourier 约定与扰动符号。',
 ('18-response',2,'spectral'):'沿用自由推迟函数的分母形式，以自能定义相互作用修正；取负虚部除 π 给谱函数，单峰近似下才化成 Lorentz 线型。',
 ('18-response','example','spectral'):'使用已得 Lorentz 线型：先读半宽 Γ，再得 FWHM=2Γ 与占据寿命 ℏ/(2Γ)，不把振幅寿命混入。',
 ('19-disorder',1,'scales'):'按前文定义比较 L、平均自由程、局域长度和去相干长度，区分弹道、扩散与可见局域化区间。',
 ('19-disorder','example','ipr'):'直接用归一概率的平方和：均匀铺在 M 点时每点概率 1/M，IPR 为 1/M，不必重新证明上下界。',
 ('20-topology',2,'ssh'):'引用前文的手征反对易与固定晶胞绕数；边界零模还需对应的实际截断和开链方程，不能只从近零本征值判断。',
 ('20-topology',3,'berry'):'这里沿用 Berry 曲率与规范拼接的整数性。当前只把一维闭环几何相位推广为二维 BZ 上的面积分。',
 ('20-topology','example','ssh'):'把交换后的 t₁、t₂ 放进已有能量公式，谱保持不变；再比较复平面圆的中心与半径，绕数可以改变。',
 ('21-low-dimensional','example','landauer'):'把每个自旋分辨通道的 Tn 相加，再乘已得 e²/h；若把两自旋合为一组，才改用 2e²/h。',
 ('22-numerics',1,'matrix'):'沿用前文的有限矩阵与变分界，重新声明尺寸和守恒扇区；有限模型的残差很小并不证明热力学极限已收敛。',
 ('22-numerics',5,'evidence'):'按前文误差来源分别保存收敛证据与实际输入；相同算法给出一致结果仍需独立物理极限核对。',
 ('22-numerics','example','matrix'):'用已知的余弦色散检查有限矩阵的允许 k 值与能量；同时计算残差、正交性和迹，而非只核对一条能级。',
 ('23-experiments','example','activation'):'直接将拟合的 lnρ 对 1/T 斜率乘 kB 得 Ea；只有额外满足本征载流子模型时，才把 Ea 解释成约 Eg/2。',
 ('24-projects',2,'bandproject'):'这里专用前文的同谱 SSH 反例：谱只含键的平方和与乘积，端态判断还须加入本征态、对称性与切口。',
 ('24-projects',4,'sshscan'):'沿用前文 rᴺ 的有限端态重叠预测，对 ln min|E| 随 N 的斜率验收；min|E|、两态劈裂与体隙分开报告。',
 ('24-projects','example','sshscan'):'将数值结果与前文预测逐项比较，并写明控制变量、尺寸、误差与适用区间，结论强度不超过已有证据。',
 ('25-ising-transfer',1,'transfer'):'使用前文逐键权重的构造：相邻指标求和变成矩阵乘法，闭环取迹；λ± 直接沿用该 2×2 矩阵的特征根。',
 ('25-ising-transfer',4,'transfer'):'以小环全枚举作为独立核对，和已经求出的 Tr(Tᴸ) 比较；这一步检验实现，不重新定义另一套配分函数。',
 ('25-ising-transfer','example','thermo'):'令 βJ=1，直接代入已得 u/J=−tanhβJ 与 C/(LkB)=(βJ)²sech²βJ。',
 ('25-ising-transfer','example','correlation'):'在相同 βJ 下使用前文 ξ=−1/ln tanhβJ；长度仍以格点计，不把热容峰当相变。',
 ('26-transverse-ising',2,'spectrum'):'用前文已算出的 JW 正常项 2J(g−cosk) 和配对项 2Jsink 组成 Nambu 块，直接代入二态谱。',
 ('26-transverse-ising',4,'spectrum'):'以二进制自旋矩阵实现同一个模型，再和已得有限 JW 能量核对；周期偶链必须使用正确的宇称网格。',
 ('26-transverse-ising','example','spectrum'):'分别代入 h=0 或 J=0 的可解极限，核对 −JL、−hL 与单翻转 2h；不把有限宇称双态劈裂当体隙。',
 ('27-spin-chains',1,'twospins'):'沿用前文总自旋平方的恒等式，代入 Stot=0、1 与 Si²=3/4，直接读取 singlet、triplet 能量。',
 ('27-spin-chains',3,'free'):'这里保留 XX 的跃迁 J/2，新增 XY 各向异性配对 Jγ/2；将两项 Fourier 系数代入已有 Nambu 二态谱。',
 ('27-spin-chains','example','twospins'):'把产品态的对角期望 −J/4 与已求出的 singlet −3J/4 比较；差额来自 J/2 横向交换的相干叠加。',
 ('28-ssh-boundaries',1,'zero'):'直接沿用前文零能 B 子格方程得到的递推 ψA,j+1=−(t₁/t₂)ψA,j，再把幂律包络写成指数。',
 ('28-ssh-boundaries','example','zero'):'将算例 t₁/t₂ 代入幅度比与 ξ；概率衰减率是幅度比的模平方，不能把两者当成同一个指数。',
 ('29-kitaev-chain',1,'bdg'):'沿用已定义的 Nambu 次序和 Dᵀ=−D，直接装配四个块；1/2 与负空穴块来自前文的反对易重排。',
 ('29-kitaev-chain','example','majorana'):'代入 μ=0、|Δ|=t，使用前文实际展开的 Majorana 键项判断哪两个端分量未配对；标签随配对符号互换。',
 ('30-hubbard-chain',1,'dimer'):'把本例 singlet 块的 0、U、−2t 代入已得二态本征值，取低根；triplet 为零，所以交换劈裂为 −E₀。',
 ('30-hubbard-chain',4,'charge'):'沿用有序产生算符定义的 Fock 基底。每跨过一个已占据轨道带一个负号，依次执行湮灭与产生即可。',
 ('30-hubbard-chain','example','dimer'):'将给定 U/t 代入精确二聚体劈裂，再与前文 4t²/U 的强耦合首项比较；相对误差按精确值归一。',
 ('31-square-lattice',1,'band'):'对前文二维色散按 kx、ky 求一阶导得到速度；费米线再由给定填充确定的 μ 截取。',
 ('31-square-lattice',3,'band'):'把四条新增对角键的相位乘积相加得到 −4t′coskxacoskya；再检查原来的 k→k+Q 反号关系是否保留。',
 ('31-square-lattice','example','band'):'将 Γ 点余弦展开到二阶，直接和已知抛物带的 ℏ²q²/(2m*) 比系数；t′ 不为零时曲率须重算。',
 ('32-honeycomb-graphene',1,'bonds'):'先沿用三条实际键的相位和 f(k)，再把 ±M 与 −tf 代入二态谱；几何键长 aCC 不换成 Bravais 周期。',
 ('32-honeycomb-graphene',4,'bonds'):'这里使用前文 fcell=e⁻ⁱᵏ·δ¹f 的酉换基关系。能谱不变，但跨 BZ 边界的波函数必须保持同一规范。',
 ('32-honeycomb-graphene','example','dirac'):'把算例 t 与键长 aCC 代入已经由 K 点一阶展开求得的 vF=3taCC/(2ℏ)，只在锥顶附近解释该速度。',
 ('33-ising-monte-carlo',3,'statistics'):'沿用前文关于有限 |m| 背景、自相关和方差热容的判断；读图时同时比较系统尺寸和统计误差。',
 ('33-ising-monte-carlo',4,'metropolis'):'小系统按相同键规则全枚举，核对局域 ΔE 与平衡平均；详细平衡成立还须配合遍历性及足够平衡化。',
 ('33-ising-monte-carlo','example','statistics'):'将序列长度与观测量的 τint 代入 Neff=N/(2τint)，不把每次保存的样本都算成独立观测。',
 ('34-xy-bkt',1,'gradient'):'把每条有向键的相位差 wrap 后环加；未折回差分和为零，所以折回和只能是 2π 的整数倍。',
 ('34-xy-bkt','example','gradient'):'在给定构型逐格元使用同一绕数定义，并核对边界总涡量；它描述构型，不替代平衡涡旋密度。',
 ('35-chern-models',0,'curvature'):'把四个 Dirac 点的质量与手征符号代入前文逐锥积分的结果；只有质量不为零的有隙区间才能给分段整数。',
 ('35-chern-models',2,'curvature'):'这里直接使用已得下带解析曲率核对离散积分的符号；随机本征相位测试另检验规范不变性。',
 ('35-chern-models',4,'links'):'沿用前文关于主值通量折回的条件检查网格；得到接近整数的数值并不单独说明已解析曲率集中区域。',
 ('35-chern-models','example','curvature'):'将给定 m 代入已得 QWZ 分段相图，再检查是否落在闭隙点；数值网格结果只在有隙区与其比较。',
}
