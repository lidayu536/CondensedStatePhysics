from . import add,bind,step as s

C='13-second-quantization'
add(C,'fock','占据数、统计代数与 Hilbert 空间','给定一组正交单粒子模；Bose 或 Fermi 统计是物理输入。',[
 s('用占据数代替粒子标签','可区别的模保留标签，不可区别的粒子无需逐个编号。单轨道自旋电子有两个独立 Fermi 模。',r'|n_1,n_2,\ldots\rangle,\quad n_i\in\{0,1\}\ (\text{Fermi}),\quad n_i=0,1,\ldots\ (\text{Bose})'),
 s('用算符实现交换的符号','Bose 对易与 Fermi 反对易分别实现对称与反对称。Fermi 情况 (c†)²=0，所以不能在同一模重复产生粒子。',r'[b_i,b_j^\dagger]=\delta_{ij},\qquad\{c_i,c_j^\dagger\}=\delta_{ij},\quad n_i^2=c_i^\dagger(1-c_i^\dagger c_i)c_i=n_i'),
 s('逐点数局域状态再相乘','每格点可以空、上、下、双占据，共四态；L 个格点的全部 Fock 空间是局域空间的张量积。',r'\dim\mathcal H=2^L\ (\text{无自旋}),\qquad\dim\mathcal H=4^L\ (\text{自旋电子})')],
 '固定总粒子数时取组合数扇区，不能仍把 4ᴸ 当实际矩阵阶数。Bose 模若不设占据截断，局域维数无限。')
add(C,'operators','二次项与四次项怎样从粒子哈密顿量得到','选择正交轨道 wᵢ(r)，展开场算符 ψσ(r)=Σᵢwᵢ(r)cᵢσ。',[
 s('单粒子项只搬动一个粒子','将场展开代入 ∫ψ†hψ，空间积分收进矩阵元，留下一个湮灭和一个产生算符。',r'H_0=\sum_{ij\sigma}h_{ij}c_{i\sigma}^\dagger c_{j\sigma},\quad h_{ij}=\int d\mathbf r\,w_i^*h w_j'),
 s('两体势同时处理两个粒子','正规序保证先湮灭两个再产生两个；1/2 去除有序粒子对的重复计数。',r'H_{\rm int}=\tfrac12\sum_{ijkl,\sigma\sigma^{\prime}}V_{ijkl}c_{i\sigma}^\dagger c_{j\sigma^{\prime}}^\dagger c_{k\sigma^{\prime}}c_{l\sigma}'),
 s('只保留同一轨道的排斥','空间积分给 U；同自旋同轨道项因 Pauli 为零，两种异自旋次序抵消前面的 1/2。',r'U=\iint d\mathbf r d\mathbf r^{\prime}|w_i(\mathbf r)|^2V(\mathbf r-\mathbf r^{\prime})|w_i(\mathbf r^{\prime})|^2,\quad H_U=U\sum_i n_{i\uparrow}n_{i\downarrow}')],
 'Hubbard 的局域截断是模型近似。屏蔽、轨道选择和被消去的高能态会改变有效 U。')
bind(C,['fock','fock','operators','operators'],'fock')

C='14-interactions'
add(C,'screening','Thomas—Fermi 屏蔽长度的来源','静态、缓变、弱电势，电子局域可压缩，背景介电常数 ε=ε₀εr。',[
 s('电势改变局域电子能量','电子势能 −eφ 使有效化学势升高 eφ；对密度线性展开。',r'\delta n=(\partial n/\partial\mu)e\phi,\quad\rho_{\rm ind}=-e^2(\partial n/\partial\mu)\phi'),
 s('把感应电荷代回 Poisson 方程','将诱导项移到左边，定义正的屏蔽波数。T=0 独立电子压缩率为每体积 DOS。',r'(\nabla^2-k_{\rm TF}^2)\phi=-\rho_{\rm ext}/\epsilon,\quad k_{\rm TF}^2=\frac{e^2}{\epsilon}\frac{\partial n}{\partial\mu}'),
 s('求点电荷的球对称解','r>0 的方程对 rφ 化成一维常系数方程，保留无穷远衰减解；原点电通量固定系数。',r'\phi(r)=\frac{Q}{4\pi\epsilon r}e^{-k_{\rm TF}r}')],
 'TF 近似不含 Friedel 振荡，绝缘体不能机械套用金属的常 DOS。长度 kTF⁻¹ 由压缩率而来。')
add(C,'quasiparticle','准粒子峰、寿命与费米液体范围','正常费米液体、稳定费米面，假设自能在该点可展开；这不是所有相互作用态的定理。',[
 s('在准粒子根附近展开 Dyson 分母','根满足 E*=ξ+ReΣ，能量导数改变极点斜率与留数。',r'G^R\simeq\frac{Z}{E-E^*+i\Gamma},\quad Z=[1-\partial_E\operatorname{Re}\Sigma]^{-1},\quad\Gamma=-Z\operatorname{Im}\Sigma'),
 s('用泡利约束估计衰变相空间','两个末态必须在费米面外、空穴在内部，能量守恒去掉一个积分；剩余两小能窗给 ε²，热展宽给 T²。',r'\Gamma\propto(E-\mu)^2+(\pi k_BT)^2'),
 s('分开幅度与概率寿命','极点 Fourier 变换给振幅 e⁻Γt/ℏ，概率为其平方，所以本约定的占据寿命为 ℏ/(2Γ)。当 Γ/|E−μ|→0 才形成长寿低能激发。',r'\tau_{\rm qp}=\hbar/(2\Gamma)')],
 '二维可能带对数修正，临界金属与 Luttinger 液体可失效；不能从一个平滑谱峰单独证明费米液体。',kind='近似与相空间估计',refs=['mitsolid'])
add(C,'exchange','从 Hubbard 虚跃迁得到反铁磁超交换','半填充，U≫t>0，先看两个相邻单占据点；低能空间不含真实双占据。',[
 s('先消去高能分量，说明二阶算符的来源','令 P 选两点各单占据、Q 选一空一双。一次跃迁把 P 变到 Q，所以 PHtP=0。将本征方程投影到 Q，在 |E|≪U 且只取最低阶时有 QHUQψQ≈−QHtPψP；解出 ψQ，再代回 P 行，即得到下面的二阶修正及负号。',r'|\psi_Q\rangle\simeq-(QH_UQ)^{-1}QH_tP|\psi_P\rangle,\quad H_{\rm eff}^{(2)}=-P H_tQ\,(QH_UQ)^{-1}QH_tP'),
 s('用反对易关系算清 2t 从哪里来','固定轨道序 (1↑,1↓,2↑,2↓)，定义 Di=c†i↑c†i↓|0⟩。逐项作用 −t(c†1σc2σ+h.c.)：两个异自旋产品态分别变成 −t(D₁+D₂) 和 +t(D₁+D₂)，所以 singlet 的差相加后给 −2tD+。双占据为自旋零，守自旋跃迁不能把 triplet 变到该态。于是上一行的唯一 singlet 分母为 U、矩阵元平方为 4t²。',r'|S\rangle=\frac{c^\dagger_{1\uparrow}c^\dagger_{2\downarrow}-c^\dagger_{1\downarrow}c^\dagger_{2\uparrow}}{\sqrt2}|0\rangle,\quad |D_+\rangle=(|D_1\rangle+|D_2\rangle)/\sqrt2,\quad H_t|S\rangle=-2t|D_+\rangle,\quad\delta E_s=-4t^2/U,\quad\delta E_t=0'),
 s('用自旋算符重写两种本征值','S₁·S₂ 在 s、t 中为 −3/4、1/4，所以减去常数 1/4 后恰好给 −1、0。',r'H_{\rm eff}=J_{\rm ex}\sum_{\langle ij\rangle}(\mathbf S_i\cdot\mathbf S_j-\tfrac14),\quad J_{\rm ex}=4t^2/U>0')],
 '这里 S=σ/2 为无量纲自旋。t=0.1 eV、U=2 eV 给 J=0.02 eV。若 U 不大、偏离半填充或有多轨道，此有效模型要修改。',depends=['30-hubbard-chain/dimer'])
bind(C,['screening','quasiparticle','exchange','exchange'],'exchange')

C='15-magnetism'
add(C,'moments','局域矩的 Curie 响应和自旋模型的符号','独立两态矩 ±μ，场 B；后续 Ising 自旋 s=±1，量子 Heisenberg S=σ/2。',[
 s('先把磁场能写进配分函数','两能量为 ∓μB，磁矩平均值由两态权重之差给出。',r'Z=2\cosh(\beta\mu B),\quad\langle M\rangle=\mu\tanh(\beta\mu B)'),
 s('弱场展开得到 Curie 规律','tanhx≈x，对 B 求导，N 个独立矩相加。若用 H 作自变量，SI 磁化率还要相应的 μ₀ 因子。',r'\left.\frac{\partial M_{\rm tot}}{\partial B}\right|_0=\frac{N\mu^2}{k_BT}'),
 s('逐键判断铁磁或反铁磁','Ising 写 −Jsᵢsⱼ，J>0 时同向能量低；Heisenberg 常写 +J Sᵢ·Sⱼ，J>0 时 singlet 低。符号相反来自定义。',r'E_{\rm Ising}^{\parallel}=-J,\quad E_{\rm Ising}^{\rm anti}=J,\qquad E_s^{\rm Heis}=-3J/4,\ E_t=J/4')],
 '局域矩可以在没有长程序的温区存在；巡游电子的 Pauli 响应取决于费米面附近 DOS，不能由独立两态 Curie 模型直接推出。')
add(C,'meanfield','Ising 平均场方程与临界温度','均匀磁化 m=⟨s⟩，配位数 z，H=−JΣsᵢsⱼ−hΣsᵢ。',[
 s('分开均值与涨落','丢弃 δsᵢδsⱼ，仅保留均值和一阶涨落；每点因此感受 h+zJm。',r's_i s_j\simeq m s_i+m s_j-m^2'),
 s('解一只自旋再要求自洽','有效场下两态配分函数为 2cosh[β(h+zJm)]，计算平均值并令其等于原来的 m。',r'm=\tanh[\beta(zJm+h)]'),
 s('检查零磁化何时失稳','h=0、小 m 时线性化，右边斜率 βzJ 超过 1 就出现非零自洽解。',r'1=\beta_c zJ,\qquad k_BT_c^{\rm MF}=zJ')],
 '一维 z=2 得错误的有限 Tc，是丢弃长距离涨落的后果；精确转移矩阵给任意 T>0 无自发序。',depends=['25-ising-transfer/transfer'])
add(C,'spinwaves','Goldstone 涨落为何限制低维磁序','短程相互作用、连续旋转对称、有限温度；不适用于离散 Ising 对称或显式各向异性开隙。',[
 s('缓慢扭转只付梯度能','均匀转动不改能量，最低空间变化项为刚度乘梯度平方；Fourier 后每模系数为 ρq²。',r'F[\theta]=\frac\rho2\int d^dr\,(\nabla\theta)^2,\quad\langle|\theta_q|^2\rangle=\frac{k_BT}{\rho q^2}'),
 s('检查长波积分是否收敛','角涨落积分小 q 部分为 ∫dq qᵈ⁻³，d≤2 时随系统尺寸发散，常规有序方向受到破坏。',r'\langle\theta^2\rangle\sim\frac{k_BT}{\rho}\int_{1/L}^{\Lambda}dq\,q^{d-3}'),
 s('辨认动态色散和静态结论的区别','铁磁 Holstein—Primakoff 二次展开给 εq=JS[z−Σδeⁱqδ]∝q²；反铁磁可为线性色散，但相同静态梯度能仍导致低维热涨落。',r'\varepsilon_q^{\rm ferro}\simeq JS a^2q^2\quad(\text{超立方最近邻})')],
 '这给 Mermin—Wagner 结论的自旋波动机，严格定理还需对称性与相互作用范围条件；二维可出现 BKT 准长程序。',kind='低能推导与定理条件',refs=['field'])
add(C,'pauli','Pauli 顺磁为何没有 Curie 的 1/T 主项','独立电子、T≪TF、弱场、g≈2，D(EF) 包括两种自旋；只算自旋，未含轨道抗磁。',[
 s('Zeeman 场向相反方向移动两自旋带','单电子磁矩幅值约为 μB，两个自旋分支相对零场能量偏移 ∓μBB；每支零场 DOS 为总 DOS 的一半。',r'\varepsilon_{\uparrow/\downarrow}(k)=\varepsilon(k)\mp\mu_BB,\quad D_\uparrow=D_\downarrow=D/2'),
 s('只在费米面附近重新分配占据','将两种填充上限分别移到 EF±μBB，一阶增加数与减少数正好相消，所以总 N 一阶不变。',r'\delta N_\uparrow=\tfrac12D(E_F)\mu_BB,\quad\delta N_\downarrow=-\tfrac12D(E_F)\mu_BB'),
 s('计算净磁矩并对场求导','每种自旋沿场磁矩符号相反，数差乘 μB。参与者是能宽 μBB 内的费米面态，而非全部电子各自独立热转向。',r'M_{\rm tot}=\mu_B(N_\uparrow-N_\downarrow)=\mu_B^2D(E_F)B,\quad\chi_B=\partial_BM_{\rm tot}=\mu_B^2D(E_F)')],
 '若磁化率定义为单位体积对 H 的导数，SI 下为 μ₀μB²D(EF)/V。光滑 DOS 给温度二阶修正；相互作用可重整化该值，轨道部分另算。',depends=['08-fermi-gas/count'])
bind(C,[['moments','pauli'],'moments','meanfield','spinwaves'],'meanfield')

C='16-phase-transitions'
add(C,'landau','Landau 自由能从对称性到稳定解','均匀实标量序参量，零场有 m→−m 对称，假设自由能可局部解析展开；b>0。',[
 s('对称性删除奇次项','h 与 m 共轭，外场能为 −hm；把二次系数在临界点附近线性展开是近似而非恒等式。',r'f=f_0+\tfrac12a m^2+\tfrac14b m^4-hm,\quad a=a_0(T-T_c)'),
 s('驻点后还须判断曲率','令 f′=0，零场解 m=0 或 m²=−a/b；f″=a+3bm² 判定稳定性。',r'am+bm^3=h,\quad m_0=\begin{cases}0&a>0,\\\pm\sqrt{-a/b}&a<0.\end{cases}'),
 s('比较自由能和响应','非零解代回使自由能降低 a²/(4b)；对驻点式求 h 导数得到磁化率。',r'\Delta f=-a^2/(4b),\quad\chi=\frac{\partial m}{\partial h}=\frac1{a+3bm_0^2}')],
 'a=−2、b=2 时 m=±1、Δf=−0.5。平均场临界指数不普遍等于低维真实指数；b<0 必须保留更高偶次项。')
add(C,'correlation','梯度项怎样产生关联长度','在无序相 a>0 作 Gaussian 近似，κ>0，采用相同 Fourier 归一化。',[
 s('允许序参量慢变','最低旋转不变梯度项为 κ(∇m)²/2，变分分部积分给 −κ∇²m。',r'F=\int d^dr[am^2/2+\kappa(\nabla m)^2/2-hm],\quad(a-\kappa\nabla^2)m=h'),
 s('在动量空间解线性方程','∇² 变成 −q²，响应核分母为 a+κq²；通过提取 a 定义 ξ。',r'\chi(q)=\frac1{a+\kappa q^2}=\frac{a^{-1}}{1+q^2\xi^2},\quad\xi=\sqrt{\kappa/a}'),
 s('热涨落由同一二次核控制','对每个 Gaussian 模应用均分定理，得到关联谱 kBTχ(q)；在实空间大距离指数包络为 e⁻ʳ⁄ξ，前面还有维数相关幂次。',r'\langle m_qm_{-q}\rangle_c=\frac{k_BT}{a+\kappa q^2}')],
 'ξ 在此随 |T−Tc|⁻¹⁄² 增长，这是 Gaussian 指数。临界附近四次项和涨落可能改变它。')
add(C,'rg','粗粒化后为何会出现普适性','局域标量场，先在 Gaussian 固定点附近按尺度估算；这一步不替代完整 RG 流计算。',[
 s('删去短波再恢复截止尺度','把场分成高低动量，积分高动量生成低能有效参数；坐标 r=b r′ 恢复截止。',r'e^{-S_{\rm eff}[\phi_<]}=\int\mathcal D\phi_>e^{-S[\phi_<+\phi_>]}'),
 s('用梯度项固定场的缩放','要求 ∫(∇φ)² 的系数不变，得 φ(r)=b⁻⁽ᵈ⁻²⁾⁄²φ′(r′)。质量和四次项据此分别缩放。',r'a^{\prime}=b^2a,\qquad u^{\prime}=b^{4-d}u\quad(\text{树级})'),
 s('按长尺度的命运区分参数','d<4 时四次项增强，Gaussian 近似难控；同维数、同对称性、同相互作用范围的模型可能流向同一固定点，微观差别成为无关参数。',r'y_u=4-d,\quad d_c=4')],
 '“可能”须由稳定固定点证实；长程相互作用、守恒动力学或拓扑项可以改变分类。树级缩放不算出所有真实指数。',kind='尺度推导',refs=['field'])
bind(C,['landau','landau','correlation','rg'],'landau')

C='17-superconductivity'
add(C,'london','从相位刚度到磁场排斥','带电凝聚场 ψ=|ψ|eⁱθ，局域平衡、弱场且密度近似均匀；q 是凝聚粒子带符号的电荷。',[
 s('规范协变梯度决定电流','最小耦合动能的相位部分对 A 求负变分，得到超流电流；这里 m* 是对质量。',r'\mathbf j_s=\frac{q|\psi|^2}{m^*}(\hbar\nabla\theta-q\mathbf A)'),
 s('在无涡旋区域取旋度','光滑相位梯度旋度为零，再用 ∇×A=B。',r'\nabla\times\mathbf j_s=-\frac{q^2|\psi|^2}{m^*}\mathbf B=-\frac{\mathbf B}{\mu_0\lambda^2}'),
 s('结合静磁 Maxwell 方程','∇×B=μ₀j、∇·B=0，两次旋度给 −∇²B，平面边界保留衰减解。',r'\nabla^2\mathbf B=\mathbf B/\lambda^2,\quad\lambda^2=\frac{m^*}{\mu_0q^2|\psi|^2},\quad B(x)=B(0)e^{-x/\lambda}')],
 '零电阻只说明既有磁通可不衰减；London 方程给平衡场分布和穿透深度，才表达 Meissner 排斥。')
add(C,'bcs','BCS 能隙、临界温度与数值比值','各向同性 s 波、弱吸引、常单自旋 DOS N₀、能量截止 Ec≫Δ,kBT；λ=gN₀≪1。',[
 s('先说明平均场矩阵的来源','取吸引模型 −gΣkk′b†k bk′，bk=c−k↓ck↑，g>0。将 b=⟨b⟩+δb 代入并舍去 δb†δb，定义 Δ=gΣ⟨bk⟩，便留下 −Δb†−Δ*b。固定整体相位使 Δ 为实数，在 Ψ=(ck↑,c†−k↓) 基底得到下列矩阵。',r'\mathcal H_k=\begin{pmatrix}\xi_k&-\Delta\\-\Delta&-\xi_k\end{pmatrix}'),
 s('引用二态谱，再计算新的反常平均','代入第 02 章通式 E₁=ξ、E₂=−ξ、v=−Δ，得 E=√(ξ²+Δ²)。定义单粒子关联矩阵 Rαβ=⟨Ψβ†Ψα⟩。由 Hk²=E²I 构造投影 P±=(I±Hk/E)/2；在能量基中用 Fermi 占据 f(±E)，所以 R=f(E)P++f(−E)P−。其 12 元即 ⟨c−k↓ck↑⟩，由此算出反常平均。',r'R=\frac12\left[I-\frac{\mathcal H_k}{E_k}\tanh\frac{\beta E_k}2\right],\quad\langle b_k\rangle=\frac{\Delta}{2E_k}\tanh\frac{\beta E_k}2'),
 s('把定义闭合成自洽方程','将上一行代回 Δ=gΣ⟨bk⟩。非零 Δ 时约去 Δ；单自旋 DOS N₀ 近似常数，把 ξ 从 −Ec 到 Ec 的偶函数积分合为两倍，抵消 1/(2E) 的 2。λ=gN₀，因此得到能隙方程。临界点取非零解趋向零的极限。',r'\frac1\lambda=\int_0^{E_c}\frac{d\xi}{\sqrt{\xi^2+\Delta^2}}\tanh\frac{\sqrt{\xi^2+\Delta^2}}{2k_BT}'),
 s('零温积分能实际做完','tanh→1，积分是 asinh(Ec/Δ)，弱耦合时近似 ln(2Ec/Δ)。',r'\lambda^{-1}=\operatorname{arsinh}(E_c/\Delta_0)\simeq\ln(2E_c/\Delta_0),\quad\Delta_0\simeq2E_ce^{-1/\lambda}'),
 s('临界点令 Δ→0','令 x=ξ/(2kBTc)，需要 ∫₀ᴬtanhx dx/x。将 tanhx=1−2/(e²ˣ+1) 展开并积分，常数项为 ln(4eᴳ/π)，G 为 Euler 常数。',r'\int_0^A\frac{\tanh x}{x}dx=\ln A+\ln\frac{4e^{\gamma_E}}\pi+o(1),\quad k_BT_c=\frac{2e^{\gamma_E}}\pi E_ce^{-1/\lambda}'),
 s('消去不可直接测的截止和耦合','两式相除后 Ec 和指数抵消，得到弱耦合比值。它是 Δ 而非 2Δ 与 Tc 的比。',r'\frac{\Delta_0}{k_BT_c}=\pi e^{-\gamma_E}\simeq1.76388,\qquad\frac{2\Delta_0}{k_BT_c}\simeq3.52775')],
 '对 Tc=10 K，Δ₀≈1.520 meV。强耦合、各向异性或不同配对对称性可偏离此比值。对数积分体现费米面配对不稳定性，单个 Cooper 对与多体 BCS 的指数系数不可混用。',refs=['mitsolid','solid'])
add(C,'gl','GL 方程、两种长度与临界参数','Tc 附近、缓变凝聚场，β>0；系数来自现象学或对微观 BCS 的近临界展开。',[
 s('对 ψ* 变分得到方程','自由能包含最低幅度项和规范协变梯度项；分部积分得到动能算符。',r'F=\int d^3r\left[\alpha|\psi|^2+\tfrac\beta2|\psi|^4+\tfrac1{2m^*}|(-i\hbar\nabla-q\mathbf A)\psi|^2+\tfrac{B^2}{2\mu_0}\right]'),
 s('均匀解与恢复距离','无场时 αψ+β|ψ|²ψ=0 得 |ψ₀|²=−α/β。梯度能与二次幅度能比较，定义相干长度。',r'\frac{(-i\hbar\nabla-q\mathbf A)^2}{2m^*}\psi+\alpha\psi+\beta|\psi|^2\psi=0,\quad\xi=\sqrt{\frac{\hbar^2}{2m^*|\alpha|}}'),
 s('把电流屏蔽长度与相干长度比较','λ 来自 London 方程。界面能的严格符号需解 GL 的正常/超导界面边值问题；κ=1/√2 时能量可配成平方加边界项，界面能为零，两侧对应 I、II 型。',r'\kappa=\lambda/\xi,\quad B_c=|\alpha|\sqrt{\mu_0/\beta},\quad\kappa_c=1/\sqrt2')],
 'κ 的临界值是单分量局域 GL 的界面能结果，不从“有两种长度”自动推出；远离 Tc、多组分和非局域体系需要额外理论。',kind='变分推导与界面判据',depends=['17-superconductivity/london'],refs=['solid'])
add(C,'phase','磁通量子与 Josephson 关系的相位来源','闭合环路在无超流深处；弱连接只保留首阶隧穿耦合。',[
 s('波函数单值要求相位整圈变 2πn','远离边界与涡芯 j=0，故 ℏ∇θ=qA；环积分将相位绕数联系磁通。有限环一般量子化的是磁通子。',r'q\Phi=\hbar\oint\nabla\theta\cdot d\mathbf l=nh,\qquad|\Phi_0|=h/|q|=h/(2e)'),
 s('弱连接能量只依赖相位差','最低周期偶函数写作 −EJcosφ；粒子数差与相位共轭，电流为能量对相位导数乘 2e/ℏ。',r'I=\frac{2e}{\hbar}\partial_\varphi(-E_J\cos\varphi)=I_c\sin\varphi,\quad I_c=2eE_J/\hbar'),
 s('电压使两端相位累积速率不同','电势差对应一对粒子的能差 2eV；用 Schrödinger 相位演化，相位差变化率为能差/ℏ。',r'\dot\varphi=2eV/\hbar,\qquad f_J=2e|V|/h')],
 'φ 必须是含 A 线积分的规范不变相位差；电压、相位方向反转会同时改变符号。高透明结可有高阶谐波。')
add(C,'bcs-integral','BCS 积分中的 Euler 常数不是拟合参数','仅计算弱耦合临界温度所需的无量纲积分；Γ 函数、η(s) 为交错 zeta 函数。',[
 s('先分部积分隔离 ln A','令 u=tanhx、dv=dx/x，交换选择后得到边界项与 sech² 权重的对数矩；x→0 的 xlnx 为零。',r'I(A)=\int_0^A\frac{\tanh x}{x}dx=\tanh A\ln A-\int_0^A\ln x\,\operatorname{sech}^2x\,dx'),
 s('用 Mellin 矩计算对数积分','展开 sech²x=4Σn≥1(−1)ⁿ⁻¹n e⁻²ⁿˣ，在绝对收敛区逐项积分，再解析延拓至 s=1；对 s 求导正好插入 ln x。',r'M(s)=\int_0^\infty x^{s-1}\operatorname{sech}^2x\,dx=2^{2-s}\Gamma(s)\eta(s-1),\quad J=M^{\prime}(1)'),
 s('写清用到的标准特殊函数值','Γ(1)=1、Γ′(1)=−γE、η(0)=1/2、η′(0)=ln(π/2)/2；代入乘积对数导数，得到 J=ln(π/4)−γE。',r'J=-\ln2-\gamma_E+\ln(\pi/2)=\ln(\pi/4)-\gamma_E'),
 s('回到大 A 极限','sech² 权重的尾积分指数衰减、tanhA→1，故常数为 −J，再将 A=Ec/(2kBTc) 代回自洽式。',r'I(A)=\ln A+\ln(4e^{\gamma_E}/\pi)+o(1)')],
 '这是积分常数的求值，并显式列出特殊函数恒等式输入；弱耦合近似要求 A≫1。数值检查可直接积分 tanhx/x 后减 lnA 验证常数。',kind='积分求值',depends=['17-superconductivity/bcs'])
add(C,'interface','GL 的 1/√2 分界怎样从配平方出现','单分量局域 GL，二维截面，ψ 以均匀值归一、长度以 λ 归一，A 以 ℏ/(|q|λ) 归一。',[
 s('先把所有项无量纲化','能量以 ℏ²|ψ₀|²/(2m*λ²) 乘体积单位归一。由 ξ、λ 定义，势能系数成为 κ²/2，磁能系数成为 1；u 是无量纲序参量，b 是无量纲磁场。',r'\mathcal E=\int d^2x\,[|D u|^2+b^2+\tfrac{\kappa^2}{2}(1-|u|^2)^2],\quad D=\nabla-i\mathbf a'),
 s('用协变导数对易子重排动能','[Dx,Dy]=−ib，分部积分后有 ∫|Du|²=∫|(Dx+iDy)u|²+∫b|u|² 加表面项。把 b² 与幅度势配平方。',r'\mathcal E=\int d^2x\left[|(D_x+iD_y)u|^2+\left(b-\frac{1-|u|^2}{2}\right)^2+b+\frac{2\kappa^2-1}{4}(1-|u|^2)^2\right]+\text{表面项}'),
 s('系数为零时找到无界面能的边界点','2κ²−1=0 给 κ=1/√2。此时 Gibbs 能在临界场减去的磁通项抵消 ∫b，两平方可由一阶界面方程同时置零，得到零界面能；偏离后需解完整 GL 界面方程判断正负。',r'(D_x+iD_y)u=0,\quad b=(1-|u|^2)/2,\quad\kappa_c=1/\sqrt2')],
 '平面正常/超导界面在 κ<1/√2 有正界面能、倾向合并，κ>1/√2 为负、容许涡旋混合态；这一符号延伸来自 GL 边值解。配平方给出临界数值的来源，不能扩展到任意多分量超导。',kind='配平方与界面边值问题',depends=['17-superconductivity/gl'],refs=['solid'])
add(C,'cooper','费米面上弱吸引为什么也能形成 Cooper 束缚对','T=0、冻结已填费米海，只取总动量为零的一对相反自旋电子；上方能窗 0<ξ<Ec 内常吸引 −g。',[
 s('把双粒子波函数代入 Schrödinger 方程','写 |Ψ⟩=Σk ak c†k↑c†−k↓|FS⟩，能量相对两电子费米能取 −Eb；各分量方程把 ak 联系到同一振幅和。',r'(2\xi_k+E_b)a_k=g\sum_{k^{\prime}}a_{k^{\prime}},\quad E_b>0'),
 s('除以能量分母再把所有分量相加','非零波函数要求 1=gΣk(2ξk+Eb)⁻¹；常单自旋 DOS N₀ 把求和变积分。积分的对数在 Eb→0 时发散，任意小 λ=gN₀ 都能达到自洽。',r'\frac1\lambda=\int_0^{E_c}\frac{d\xi}{2\xi+E_b}=\frac12\ln\frac{2E_c+E_b}{E_b}'),
 s('解出束缚能并区分多体能隙','两边指数化后直接解 Eb，弱耦合得指数小束缚；这是单个 Cooper 对问题，BCS 中费米海也重排，所以指数与 Δ₀ 不同。',r'E_b=\frac{2E_c}{e^{2/\lambda}-1}\simeq2E_ce^{-2/\lambda},\quad\Delta_0\simeq2E_ce^{-1/\lambda}')],
 '假设中的吸引、截止与冻结费米海都应说明；这个计算证明所选壳层模型的配对不稳定性，不独立证明全部超导电磁性质。',depends=['17-superconductivity/bcs'],refs=['mitsolid'])
bind(C,['london',['cooper','bcs','bcs-integral'],['gl','interface'],'phase'],['bcs','phase'])
