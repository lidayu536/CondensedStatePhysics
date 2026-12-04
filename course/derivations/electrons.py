from . import add,bind,step as s

C='08-fermi-gas'
add(C,'count','费米球、态密度与简并温度','三维非相互作用、自旋二重简并、ε=ℏ²k²/(2m)，T=0 时填满至 EF。',[
 s('从允许 k 的间隔数态','周期边界每个 k 态占体积 (2π)³/V；球体积乘自旋数就是电子数。',r'N=2\frac V{(2\pi)^3}\frac{4\pi k_F^3}{3},\quad k_F=(3\pi^2 n)^{1/3}'),
 s('对累计态数求能量导数','先写 N(<ε)∝kᵈ∝εᵈ⁄²，再求导；三维得到平方根，二维常数，一维反平方根。',r'\frac{D(\varepsilon)}V=\frac1{2\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2}\sqrt\varepsilon,\quad D_d\propto\varepsilon^{d/2-1}'),
 s('将费米面能量与热能比较','用色散求 EF 和 vF，以 EF/kB 定义 TF。若 T≪TF，只有费米面附近约 kBT 窗口显著重排。',r'E_F=\frac{\hbar^2}{2m}(3\pi^2n)^{2/3},\quad v_F=\hbar k_F/m,\quad T_F=E_F/k_B')],
 'n=10²⁸ m⁻³、m=me 得 EF≈1.6925 eV、TF≈1.964×10⁴ K。高密度本身不保证无相互作用近似。')
add(C,'sommerfeld','低温电子热容为何是 γT','光滑 DOS、kBT≪EF、固定粒子数；若费米面正好在奇点，展开需重做。',[
 s('把 Fermi 阶跃的展宽单独拿出','减去 T=0 阶跃，以 x=(ε−μ)/(kBT) 展开光滑函数 φ。常数项抵消，首个非零矩来自 ∫x²eˣ/(1+eˣ)²dx=π²/3。',r'\int_0^\infty\phi(\varepsilon)f\,d\varepsilon=\int_0^\mu\phi(\varepsilon)d\varepsilon+\frac{\pi^2}{6}(k_BT)^2\phi^{\prime}(\mu)+O(T^4)'),
 s('先让粒子数保持不变','取 φ=D，令 N(T)=N(0)，确定 μ 的二阶位移，不能始终固定 μ=EF。',r'\delta\mu=-\frac{\pi^2}{6}(k_BT)^2\frac{D^{\prime}(E_F)}{D(E_F)}+O(T^4)'),
 s('再计算内能并求温度导数','取 φ=εD，将上一行 μ 位移代入。EF D′ 项恰好抵消，余下仅 D(EF)。',r'U(T)-U(0)=\frac{\pi^2}{6}D(E_F)(k_BT)^2+O(T^4),\quad C_V=\gamma T,\quad\gamma=\frac{\pi^2}{3}k_B^2D(E_F)')],
 'DOS 若是全样品的，则 γ 也是全样品的。三维自由气体 C/(NkB)=(π²/2)T/TF，体现只有小部分电子参与热激发。',refs=['stat','solid'])
bind(C,['count','count','count','sommerfeld'],'count')

C='09-bloch'
add(C,'translation','Bloch 形式从平移本征值而来','单粒子周期哈密顿量，定义 TRψ(r)=ψ(r+R)。',[
 s('利用两个算符可同时对角化','[H,TR]=0，平移群可交换，因此在能量简并空间内也能选取平移本征态。幺正性使本征值模为 1。',r'T_{\mathbf R}\psi_{n\mathbf k}=e^{i\mathbf k\cdot\mathbf R}\psi_{n\mathbf k}'),
 s('把平面波因子除掉','定义 u=e⁻ⁱᵏ·ʳψ，将平移关系代入即得 u 的晶格周期性。',r'\psi_{n\mathbf k}(\mathbf r)=e^{i\mathbf k\cdot\mathbf r}u_{n\mathbf k}(\mathbf r),\quad u_{n\mathbf k}(\mathbf r+\mathbf R)=u_{n\mathbf k}(\mathbf r)'),
 s('明确这没有解出能量','每个 k 仍需解胞内本征问题；k 与 k+G 平移相位相同，但 n 保留所有不同本征态。',r'H_{\mathbf k}=e^{-i\mathbf k\cdot\mathbf r}H e^{i\mathbf k\cdot\mathbf r}=\frac{(\mathbf p+\hbar\mathbf k)^2}{2m}+V(\mathbf r)')],
 '无序破坏严格平移；多体晶格仍有总晶体动量，但不能直接把相关多体波函数当作独立电子 Bloch 轨道。',kind='定理推导')
add(C,'gap','弱周期势为何在 Bragg 面开隙','周期势弱，先保留近简并的两平面波；其他能级远离。',[
 s('Fourier 展开周期势','矩阵元的空间积分要求相位抵消，故势只连接相差倒格矢的平面波。',r'V(\mathbf r)=\sum_{\mathbf G}V_{\mathbf G}e^{i\mathbf G\cdot\mathbf r},\quad\langle\mathbf k|V|\mathbf k-\mathbf G\rangle=V_{\mathbf G}'),
 s('把当前矩阵代入已证二态通式','第 02 章已解一般厄米二态矩阵。在该式中取 E₁=εk、E₂=εk−G、v=VG，便得到这里的能量，无须重解行列式。',r'E_\pm=\frac{\varepsilon_{\mathbf k}+\varepsilon_{\mathbf k-\mathbf G}}2\pm\sqrt{\left(\frac{\varepsilon_{\mathbf k}-\varepsilon_{\mathbf k-\mathbf G}}2\right)^2+|V_{\mathbf G}|^2}'),
 s('在简并处读出间距','Bragg 面上两裸能量相同，根号只剩 |VG|；故带间距为两倍势的该 Fourier 分量。',r'\Delta_{\rm gap}=2|V_{\mathbf G}|')],
 'VG=20 meV 得 40 meV。折叠本身只是重画同一谱，非零耦合才打开避免交叉。',depends=['05-reciprocal/bragg','02-quantum/mixing'])
bind(C,['translation','gap','translation','translation'],'gap')

C='10-tight-binding'
add(C,'projection','从轨道投影到紧束缚能带','选取正交局域轨道，只保留同胞能 ε₀ 和最近邻矩阵元 −t，周期链。',[
 s('投影不是凭空添加一个跃迁项','在选定基底计算 hij=⟨i|H|j⟩；截去远邻是一项近似。非正交轨道须先处理重叠矩阵。',r'H=\sum_j\varepsilon_0|j\rangle\langle j|-t\sum_j(|j\rangle\langle j+1|+\mathrm{h.c.})'),
 s('代入归一 Fourier 态','对 |k⟩=Σj eⁱᵏʲᵃ|j⟩/√N，左右跳跃分别给 e±ika，所有 j 的系数恢复同一 |k⟩。',r'E(k)=\varepsilon_0-t(e^{ika}+e^{-ika})=\varepsilon_0-2t\cos ka'),
 s('多个轨道仍做同一运算','胞内轨道 α、β 不再被 Fourier 消掉，因此每个 k 剩 r 阶矩阵，每自旋 r 条带。',r'H_{\alpha\beta}(k)=\sum_R h_{0\alpha,R\beta}e^{ikR},\qquad\det[H(k)-E_n(k)I]=0')],
 't>0 时带宽 4t、带底在 k=0。每带有 N 个 k 态，带数乘自旋简并才是电子容量。')
add(C,'mass','群速度与有效质量来自局部色散','窄 k 波包、孤立能带、外场变化缓慢；不计 Berry 修正。',[
 s('波包的驻相条件给速度','相位 kx−E(k)t/ℏ 对 k 的导数为零，得波包中心速度。',r'v(k)=\hbar^{-1}\partial_k E=2ta\sin(ka)/\hbar'),
 s('先交代外力为什么改变波矢','局部恒力对应势能 −Fx。由 ∂keⁱᵏˣ=ix eⁱᵏˣ 并对波包积分分部积分，位置在 k 表象为 i∂k；投影到孤立带后 Schrödinger 方程因此含 −iF∂k。它使窄波包包络沿 k 轴以 F/ℏ 平移，故得到所需受力关系。缓变外场与忽略带间跃迁正是这一步的近似。',r'i\hbar\partial_ta(k,t)=E(k)a(k,t)-iF\partial_ka(k,t),\quad\hbar\dot k=F'),
 s('外力改变 k，再对速度求导','用 ℏk̇=F，得到加速度与带曲率关系。带顶曲率可负，不能把它当自由粒子负惯性的一般声明。',r'\dot v=\frac{E^{\prime\prime}(k)}{\hbar^2}F,\quad(m^{*-1})_{ij}=\hbar^{-2}\partial_{k_i}\partial_{k_j}E'),
 s('在带底展开余弦','coska≈1−(ka)²/2，对照抛物线系数即可读出 m*；代数代入还要把 eV 转为 J。',r'E\simeq\varepsilon_0-2t+ta^2k^2,\quad m^*=\frac{\hbar^2}{2ta^2}')],
 't=1 eV、a=0.30 nm 得 m*≈0.423me。k 接近区边界时不能沿用带底常质量近似。')
bind(C,['projection','projection','mass','projection'],'mass')

C='11-semiconductors'
add(C,'holes','填充、空穴与带边抛物线','独立能带图像，完整填充价带与空导带之间有 Eg>0；忽略激子与强关联。',[
 s('完整带的总电流抵消','周期 BZ 内对能量梯度积分为零；全满带无法仅在带内重新占据来产生线性直流电流。',r'\mathbf j_{\rm full}=-\frac e\hbar\int_{\rm BZ}\frac{d^dk}{(2\pi)^d}\nabla_{\mathbf k}E(\mathbf k)=0'),
 s('少掉一个电子等价正电流贡献','移除电荷 −e 的一个价带态，使净电荷改变 +e；把价带顶反向弯曲的电子能量改记为正的空穴激发能。',r'E_c\simeq E_C+\frac{\hbar^2q^2}{2m_c},\quad E_v\simeq E_V-\frac{\hbar^2q^2}{2m_v},\quad\varepsilon_h=E_V-E_v'),
 s('直接与间接隙由动量决定','光子在晶格尺度的动量很小，垂直跃迁近似保留 k；若极值在不同 k，需声子或其他散射提供差额。',r'E_g^{\rm indirect}=\min_kE_c-\max_kE_v,\quad E_g^{\rm direct}=\min_k[E_c(k)-E_v(k)]')],
 '空穴是满带中的缺占据。半填充单带可能金属，也可能被磁序或相互作用开隙，填充判断有其模型前提。')
add(C,'carriers','有效态密度与质量作用定律','三维抛物带，非简并 f≈e⁻ᵝ⁽ε⁻μ⁾；g 包括自旋和等价谷简并。',[
 s('对 Gaussian 动量分布积分','导带占据写成能量偏移的 Boltzmann 因子，三轴积分各给 √(2πmkBT)/ℏ。',r'n=g_c\int\frac{d^3q}{(2\pi)^3}e^{-\beta(E_C-\mu+\hbar^2q^2/2m_c)}=N_Ce^{-(E_C-\mu)/(k_BT)},\quad N_C=g_c\left(\frac{m_ck_BT}{2\pi\hbar^2}\right)^{3/2}'),
 s('对价带缺占据重复计算','1−f≈e⁻ᵝ⁽μ⁻ε⁾，用价带顶作零点得到 p。相乘后化学势消掉。',r'p=N_Ve^{-(\mu-E_V)/(k_BT)},\qquad np=N_CN_Ve^{-E_g/(k_BT)}\equiv n_i^2'),
 s('本征材料满足 n=p','取两式的对数相减，解出本征化学势；若两种有效态密度不相同，它不在严格的隙中点。',r'n_i=\sqrt{N_CN_V}e^{-E_g/(2k_BT)},\quad\mu_i=\frac{E_C+E_V}{2}+\frac{k_BT}{2}\ln\frac{N_V}{N_C}')],
 'NC、NV 还随 T³⁄² 变化。只比较指数的算例须说明忽略此前因子；简并掺杂要回到 Fermi 积分。')
add(C,'doping','从电中性到掺杂温区','均匀体材料，施主受主密度给定，先考察完全电离、非简并区。',[
 s('列出带电粒子的平衡','电子与已电离受主负电，空穴与已电离施主正电；电中性决定 μ，不能独立指定 n 和 p。',r'n+N_A^-=p+N_D^+'),
 s('用质量作用定律消去 p','完全电离时令 ΔN=ND−NA，将 p=ni²/n 代入二次方程并取正根。',r'n=\frac{\Delta N+\sqrt{\Delta N^2+4n_i^2}}2,\quad p=n_i^2/n'),
 s('比较浓度而非仅凭温度命名','低温需重新求施主电离概率；中间温区 ni≪|ΔN|，多数载流子约由净掺杂决定；高温 ni≫|ΔN|，两者趋于 ni。结区则还要联合 Poisson 方程求空间电势。',r'\nabla^2\phi=-\rho/\epsilon,\quad\rho=e(p-n+N_D^+-N_A^-)')],
 '冻结区和重掺杂区不适用完全电离的二次根。结区局域不电中性，不能用均匀体方程替代整个结的电势计算。')
bind(C,['holes','holes','carriers','doping'],'carriers')

C='12-transport'
add(C,'drude','Drude 电导从稳态与交流微分方程得出','电子电荷 −e，单一抛物带，有效质量 m，常弛豫时间 τ；交流约定 e⁻ⁱωᵗ。',[
 s('平衡外力与速度衰减','将碰撞平均为 −mv/τ；直流稳态 v̇=0。电流密度是电荷乘粒子流。',r'm\dot{\mathbf v}=-e\mathbf E-m\mathbf v/\tau,\quad\mathbf j=-ne\mathbf v=\frac{ne^2\tau}{m}\mathbf E'),
 s('让时间导数变成 −iω','代入复振幅，解出 v 再乘 −ne 得交流电导，分母符号由时间约定确定。',r'\sigma(\omega)=\frac{ne^2\tau/m}{1-i\omega\tau}'),
 s('连接几何与输运参数','平均自由程约为典型速度乘 τ；金属低温取 vF。均匀导线的 E=V/ℓ、j=I/A 给出电阻。',r'\ell_{\rm mfp}\simeq v_F\tau,\quad\mu_e=e\tau/m,\quad R=\rho\ell/A,\quad\rho=1/\sigma_0')],
 'n=10²⁸ m⁻³、τ=10⁻¹⁴ s、m=me 得 σ≈2.818×10⁶ S/m。ρ 与 R 的单位不同。')
add(C,'boltzmann','半经典分布如何产生费米面电流','缓变外场、能带波包、弱散射与弛豫时间近似；以下忽略 Berry 曲率。',[
 s('用 Hamilton 方程推进波包','坐标和晶体动量的运动分别由带能梯度和 Lorentz 力决定。',r'\dot{\mathbf r}=\hbar^{-1}\nabla_k\varepsilon,\qquad\hbar\dot{\mathbf k}=-e(\mathbf E+\mathbf v\times\mathbf B)'),
 s('线性化均匀直流 Boltzmann 方程','把碰撞项写为 −δf/τ，只在驱动项使用 f₀。电子的负电荷使 δf=eτE·v ∂εf₀。',r'\delta f=e\tau\mathbf E\cdot\mathbf v\,\partial_\varepsilon f_0'),
 s('代回电流并识别权重','j=−eΣvδf/V；低温 −∂εf₀ 趋于 δ(ε−EF)，所以只有费米面附近贡献。',r'\sigma_{ij}=\frac{e^2}{V}\sum_{nk}\tau_{nk}v_i v_j(-\partial_\varepsilon f_0)')],
 'DOS 大不等于电导大，速度与输运寿命同时进入。等能散射的总概率与衰减电流的概率也不同。')
add(C,'hall','Hall 符号与热电效应的共同起点','单种电子、B 沿 z、电流沿 x，定义 RH=Ey/(jxBz)；热电约定开路 E=S∇T。',[
 s('横向开路要求 vy=0','稳态 y 分量满足 Ey+(v×B)y=Ey−vxBz=0；用 jx=−nevx 消去速度。',r'E_y=v_xB_z,\qquad R_H=-1/(ne)'),
 s('温度梯度也能驱动分布偏移','空间梯度产生 δf=−τv·∇Tf₀；把 ∂Tf₀=(ε−μ)(−∂εf₀)/T 代入，可把电响应与热响应写成同一谱权重的不同矩。',r'L_r=\int d\varepsilon\,\Sigma(\varepsilon)(\varepsilon-\mu)^r(-\partial_\varepsilon f_0),\quad S=-\frac{L_1}{eTL_0}'),
 s('低温展开首个非零奇矩','L₁ 的常数项为零，对 Σ 展开的一阶项给 π²(kBT)²/3，得到 Mott 关系。',r'S\simeq-\frac{\pi^2k_B^2T}{3e}\left.\frac{d\ln\Sigma}{d\varepsilon}\right|_{E_F}')],
 '多带体系 RH 未必等于单一密度倒数；热电符号需同时交代电压和温差方向。Mott 展开要求输运谱在 kBT 窗口平滑。',depends=['08-fermi-gas/sommerfeld'])
bind(C,['drude','boltzmann','drude','hall'],'drude')
