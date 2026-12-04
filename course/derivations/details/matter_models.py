from . import expand as d,line as l,guide as g

C='14-interactions'
g(C,'exchange','把高能双占据消去，理解能量分母、负号与交换系数的来源。',[
 (r'P,Q=1-P','低能单占据与高能一空一双空间的投影。'),
 (r'H_t,H_U','跃迁与在位排斥；双占据相对低能空间代价约为 U。'),
 (r't/U\ll1','二阶消元的小参数，不是精确二聚体求解的要求。')])
d(C,'exchange','先消去高能分量，说明二阶算符的来源',[
 l('先把同一个本征方程写成两个投影分量。',r'PHQ|\psi_Q\rangle=E|\psi_P\rangle,\quad QHP|\psi_P\rangle+QHQ|\psi_Q\rangle=E|\psi_Q\rangle','这里低能子空间的能量原点取零，且 PHP 在本阶为零。'),
 l('在第二行保留 QHUQ，忽略相对 U 很小的 E 与更高阶跃迁修正。',r'(QH_UQ)|\psi_Q\rangle\simeq-QH_tP|\psi_P\rangle','求逆后代回第一行，就出现两次跃迁与一个高能分母；整体负号也由移项确定。')])

C='15-magnetism'
g(C,'meanfield','先用平均邻居产生有效场，再检查零磁化解是否稳定。',[
 (r's_i=\pm1,\ m=\langle s_i\rangle','本单元使用经典 Ising 自旋；不同于 S=σ/2 的量子自旋。'),
 (r'z,\ h','近邻数与能量单位的外场，单点有效场为 zJm+h。')])
d(C,'meanfield','解一只自旋再要求自洽',[
 l('中心自旋的每个邻居都用平均值 m 代替，得到单点能量。',r'E(s)=-(zJm+h)s\equiv-h_{\rm eff}s','相互作用的两点关联在此处被近似，后面的单点求和是精确的。'),
 l('对 s=±1 写出权重和平均数，分母不能省。',r'Z_1=e^{\beta h_{\rm eff}}+e^{-\beta h_{\rm eff}},\quad\langle s\rangle=\frac{e^{\beta h_{\rm eff}}-e^{-\beta h_{\rm eff}}}{e^{\beta h_{\rm eff}}+e^{-\beta h_{\rm eff}}}','将这个平均值再次认作 m，便是自洽方程，而非额外定义一个独立磁化。')])
d(C,'meanfield','检查零磁化何时失稳',[
 l('零场且 m 很小时，展开 tanh，比较直线项。',r'm=\beta zJm-\frac13(\beta zJm)^3+\cdots','若 βzJ<1，小磁化被压小；若大于 1，小磁化会被放大。'),
 l('非零解刚出现时，把方程移项并除以非零 m。',r'0=(\beta zJ-1)-\frac13(\beta zJ)^3m^2+\cdots','在 m 趋零的边界只剩 βczJ=1。此处得到的是平均场临界值。')])

C='16-phase-transitions'
g(C,'landau','把“驻点”“稳定解”和“最低自由能”三个判断分开。',[
 (r'm,h','实序参量与其共轭场；h=0 时模型有 m→−m 对称性。'),
 (r'a,\ b>0','二次和四次系数；b>0 使四次截断在大幅度方向有下界。')])
d(C,'landau','驻点后还须判断曲率',[
 l('先求一阶导，只找候选平衡点。',r'\frac{\partial f}{\partial m}=am+bm^3-h,\quad h=0:\ m(a+bm^2)=0','因此候选点是 m=0，或满足 m²=−a/b 的实数解。'),
 l('再分别代入二阶导，判定哪一支稳定。',r'f^{\prime\prime}(0)=a,\quad f^{\prime\prime}(m_0)=a+3b(-a/b)=-2a','a>0 时零解稳定；a<0 时两非零解稳定，零解反而是极大值。')])
d(C,'landau','比较自由能和响应',[
 l('把非零解的平方代回自由能，两项必须一起算。',r'f(m_0)-f(0)=\frac a2\left(-\frac ab\right)+\frac b4\left(\frac{a^2}{b^2}\right)=-\frac{a^2}{4b}','相对零解的自由能降低，才说明选中的是更有利的平衡分支。'),
 l('对驻点方程关于 h 隐式求导，让 m 也随 h 变。',r'(a+3bm_0^2)\frac{\partial m_0}{\partial h}=1','响应的分母正是自由能曲率；越平坦的极小值，越容易被外场推动。')])

C='17-superconductivity'
g(C,'london','先由相位梯度求电流，再由 Maxwell 方程求磁场如何衰减。',[
 (r'q,m^*,|\psi|^2','同一种凝聚实体的电荷、质量与数密度，须采用一致约定。'),
 (r'\theta,\mathbf A','凝聚相位与矢势；单独的相位梯度不是规范不变量。'),
 (r'\lambda','磁场穿透长度，控制场的空间衰减而非时间衰减。')])
d(C,'london','规范协变梯度决定电流',[
 l('密度近似均匀时，对 ψ=|ψ|eⁱθ 求导，只留下相位部分。',r'(-i\hbar\nabla-q\mathbf A)\psi=\psi(\hbar\nabla\theta-q\mathbf A)','由此动能密度是规范不变动量的平方。'),
 l('对矢势求负变分；平方的导数带出 2，内部还带 −q。',r'f_{\rm kin}=\frac{|\psi|^2}{2m^*}(\hbar\nabla\theta-q\mathbf A)^2,\quad \mathbf j=-\frac{\delta F}{\delta\mathbf A}','两个负号抵消，得到正文中的电流关系。')])
g(C,'bcs','区分模型输入、平均场近似、矩阵谱与自洽条件，逐步得到能隙。',[
 (r'\xi_k=\varepsilon_k-\mu','以化学势为零点的正常态能量。'),
 (r'\Delta,\ g>0','配对平均场与有效吸引强度；这里选择 Δ 为实数的整体相位。'),
 (r'N_0,\lambda=gN_0','常单自旋 DOS 与无量纲耦合；能窗为 −Ec 到 Ec。'),
 (r'R_{\alpha\beta}=\langle\Psi_\beta^\dagger\Psi_\alpha\rangle','Nambu 关联矩阵；它的 12 元是反常平均，不是普通粒子数。')])
d(C,'bcs','先说明平均场矩阵的来源',[
 l('把配对算符写成均值加涨落，先展开乘积再说明删掉哪项。',r'\begin{aligned}b_k^\dagger b_{k^\prime}={}&\langle b_k^\dagger\rangle b_{k^\prime}\\&+b_k^\dagger\langle b_{k^\prime}\rangle\\&-\langle b_k^\dagger\rangle\langle b_{k^\prime}\rangle\\&+\delta b_k^\dagger\delta b_{k^\prime}\end{aligned}','舍弃最后一项是平均场近似，其余常数项保留在总自由能中。'),
 l('用 Δ 的定义合并两类线性项，正常项仍是两个自旋的动能。',r'\begin{aligned}H_{\rm MF}={}&\sum_k\xi_k(n_{k\uparrow}+n_{-k\downarrow})\\&-\sum_k(\Delta b_k^\dagger+\Delta^*b_k)+\frac{|\Delta|^2}{g}\end{aligned}','因此负的非对角元来自原吸引模型的负号。'),
 l('检查 Nambu 正常块中的空穴算符顺序。',r'\Psi_k^\dagger\begin{pmatrix}\xi_k&0\\0&-\xi_k\end{pmatrix}\Psi_k=\xi_k(n_{k\uparrow}+n_{-k\downarrow}-1)','用 cc†=1−c†c 重排后，除了不改本征态的常数，正好还原原来的正常项。')])
d(C,'bcs','引用二态谱，再计算新的反常平均',[
 l('调用已经证明的二态谱；用正负能投影把矩阵函数写出来。',r'P_\pm=\tfrac12(I\pm\mathcal H_k/E_k),\quad R=f(E_k)P_++f(-E_k)P_-','这里只在本征基中使用 Fermi 分布，再用投影换回原基。'),
 l('分别合并 I 与 Hk 的系数，用 Fermi 分布的互补关系。',r'f(E)+f(-E)=1,\quad f(E)-f(-E)=-\tanh(\beta E/2)','I 的非对角元为零，而 Hk 的 12 元为 −Δ，所以得到正号的反常平均。')])
d(C,'bcs','把定义闭合成自洽方程',[
 l('先将反常平均代回 Δ 的定义，保持求和形式。',r'\Delta=g\sum_k\frac{\Delta}{2E_k}\tanh\frac{\beta E_k}{2}','求非零配对解时才可以除以 Δ；临界点通过该解趋零的极限处理。'),
 l('将动量求和换成常 DOS 的能量积分，利用 ξ 的偶对称。',r'\begin{aligned}1&=gN_0\int_{-E_c}^{E_c}\frac{d\xi}{2E(\xi)}\tanh\frac{\beta E(\xi)}2\\&=\lambda\int_0^{E_c}\frac{d\xi}{E(\xi)}\tanh\frac{\beta E(\xi)}2\end{aligned}','对称积分的 2 抵消分母的 2；此时已按单自旋 DOS 计数，不再额外乘自旋。')])
d(C,'bcs','零温积分能实际做完',[
 l('零温时 tanh 趋于 1，使用可直接求导检查的原函数。',r'\int\frac{d\xi}{\sqrt{\xi^2+\Delta_0^2}}=\ln(\xi+\sqrt{\xi^2+\Delta_0^2})+\text{常数}','在上限 Ec 与下限 0 分别代入，注意下限给 lnΔ₀。'),
 l('先保留精确截止结果，再在 Ec≫Δ₀ 下简化。',r'\frac1\lambda=\ln\frac{E_c+\sqrt{E_c^2+\Delta_0^2}}{\Delta_0}\simeq\ln\frac{2E_c}{\Delta_0}','指数化并移项才得到指数小能隙。近似等号来自有限能窗的弱耦合极限。')])

C='18-response'
g(C,'spectral','按当前 Fourier 约定直接积分，追踪收敛因子与虚部的正负号。',[
 (r'E,\xi,\eta>0','变换能量、自由模能量与正的能量收敛因子。'),
 (r'\Gamma','谱峰半高半宽，单位为能量；不是已经除以 ℏ 的衰减率。')])
d(C,'spectral','先计算一个自由模',[
 l('把指数中的系数记为 s；其实部为正，才能在无穷远收敛。',r's=\eta-i(E-\xi),\quad \int_0^\infty e^{-st/\hbar}dt=\frac{\hbar}{s}','先在 η>0 下积分，最后再取 η 趋零。'),
 l('乘回 Green 函数定义前的 −i/ℏ，统一分母形式。',r'G_0^R=-\frac{i}{\eta-i(E-\xi)}=\frac1{E-\xi+i\eta}','分母虚部为正，是此处推迟函数的因果约定。')])

C='20-topology'
g(C,'berry','先消去动力学相位，再辨认几何相位；始终保留同一符号约定。',[
 (r'|n(\mathbf R)\rangle','随外部参数缓慢变化的归一本征态。'),
 (r'\gamma,\mathbf A=i\langle n|\nabla n\rangle','几何相位与 Berry 联络；A 依赖本征态的相位选择。'),
 (r'P_-,\hat{\mathbf d}','二态下带投影与 d 的单位向量；只在 |d|≠0 时使用。')])
d(C,'berry','把动态相位先提出',[
 l('把待定几何相位与已知动力学相位分开写入态。',r'|\psi(t)\rangle=e^{-i\int^t E(t^\prime)dt^\prime/\hbar}e^{i\gamma(t)}|n(t)\rangle','需要对两个相位以及本征态本身分别求时间导数。'),
 l('代入 Schrödinger 方程并左乘归一本征态，能量项两边相消。',r'E-\hbar\dot\gamma+i\hbar\langle n|\dot n\rangle=E','将剩余两项移项，便得到几何相位的积累率；再用参数链式法则换成路径积分。')])
d(C,'berry','把二态下带代入，留下后文可复用的结果',[
 l('从投影的定义求导，再使用 Pauli 对易恒等式。',r'\partial_iP_-=-\tfrac12(\partial_i\hat{\mathbf d})\cdot\boldsymbol\sigma,\quad [\partial_xP_-,\partial_yP_-]=\tfrac i2(\partial_x\hat{\mathbf d}\times\partial_y\hat{\mathbf d})\cdot\boldsymbol\sigma','两个负号相乘为正；Pauli 对易子的系数 2 与两个 1/2 合为 1/2。'),
 l('把迹中的自旋期望算出来，最后乘曲率定义前的 i。',r'\operatorname{Tr}(P_-\sigma_i)=-\hat d_i,\quad i\times\frac i2\times(-1)=\frac12','由此确定下带曲率的正号。改用相反 Berry 联络约定会使结果整体反号。')])

C='21-low-dimensional'
g(C,'phasefluctuation','只求相位差的涨落，避免把不受约束的整体相位误当作可观测量。',[
 (r'\rho_s','能量单位的二维相位刚度；长距离解释时应使用重整化值。'),
 (r'a,r','短程截止与两观测点的间距，取 r≫a。'),
 (r'\eta','关联函数的幂律指数，不是此章以外的收敛因子。')])
d(C,'phasefluctuation','计算相位差而不是单点绝对相位',[
 l('将两点相位差 Fourier 展开，再取模平方。',r'|e^{i\mathbf q\cdot\mathbf r}-1|^2=2[1-\cos(\mathbf q\cdot\mathbf r)]','正是这个因子消掉了 q=0 的整体相位零模。'),
 l('用极坐标面积元 q dq dφ，角平均定义 J₀。',r'\int\frac{d^2q}{(2\pi)^2}\frac{1-\cos(\mathbf q\cdot\mathbf r)}{q^2}=\frac1{2\pi}\int^{1/a}_0\frac{dq}{q}[1-J_0(qr)]','当 q≪1/r 时括号抑制贡献；主对数来自 1/r 到 1/a。'),
 l('只取长距离的主对数，短程与角平均修正进入常数。',r'\int_{1/r}^{1/a}\frac{dq}{q}=\ln(r/a)','乘回原先的 2kBT/ρs，便得到方差中 kBT/(πρs) 的系数。')])
g(C,'vortex','把梯度能积分与可放置位置计数分开，再相减形成自由能。',[
 (r'q\in\mathbb Z','相位绕行的整数绕数；这里不是粒子电荷。'),
 (r'a,L','涡芯截止与样品边界尺度。'),
 (r'E_{\rm core}','长波梯度理论无法决定的涡芯能。')])
d(C,'vortex','把相位绕行解代入梯度能',[
 l('在圆环外取 θ=qφ；角向单位长度对应半径 r 乘角度变化。',r'|\nabla\theta|^2=\frac{q^2}{r^2},\quad d^2r=r\,dr\,d\varphi','半径越大，同样一圈相位变化分布到越长的周长上。'),
 l('先做角积分，再做径向积分，两个因子分别跟踪。',r'E_v-E_{\rm core}=\frac{\rho_s q^2}{2}(2\pi)\int_a^L\frac{dr}{r}=\pi\rho_sq^2[\ln r]_a^L','对数不是由涡芯发散随意保留的结果，而是有物理上下限的圆环积分。')])

C='25-ising-transfer'
g(C,'transfer','把一串自旋求和改写成矩阵乘法，明确周期边界为什么取迹。',[
 (r's=\pm1,\ L','经典自旋值与环上的格点总数。'),
 (r'T_{ss^\prime}','相邻两个自旋的 Boltzmann 权重，不是温度。'),
 (r'\lambda_\pm','转移矩阵的两个本征值，和热力学配分函数区分。')])
d(C,'transfer','每个场能向左右各分一半',[
 l('先将哈密顿量按键拆开，检查每个场能出现两次、每次一半。',r'H=-\sum_{j=1}^L[J s_js_{j+1}+\tfrac h2(s_j+s_{j+1})],\quad s_{L+1}=s_1','因此对每条键取指数再相乘，正好还原整个 Boltzmann 权重。'),
 l('按 +、− 的顺序逐个填四个矩阵元。',r'T=\begin{pmatrix}e^{\beta(J+h)}&e^{-\beta J}\\e^{-\beta J}&e^{\beta(J-h)}\end{pmatrix}','同向自旋给正 J，异向给负 J；异向的两个场能恰好抵消。')])
d(C,'transfer','相邻指标求和就是矩阵乘法',[
 l('以三个格点的闭环为例，固定第一个自旋后先求其余指标。',r'\sum_{s_2,s_3}T_{s_1s_2}T_{s_2s_3}T_{s_3s_1}=(T^3)_{s_1s_1}','第一个自旋也要求和，所以将对角元相加，正是取迹。'),
 l('推广到 L 次矩阵乘法，并在本征基中计算迹。',r'Z_L=\operatorname{Tr}T^L,\quad T=U\operatorname{diag}(\lambda_+,\lambda_-)U^{-1}','迹在相似变换下不变，因此只需加两个本征值的 L 次幂。')])
g(C,'thermo','从同一个最大本征值求能量、热容与磁化，分清每点量和总量。',[
 (r'u=U/L,\ m','每格点能量与无量纲的每格点磁化。'),
 (r'\beta J,\beta h','求导时注意 β 随温度变化，J、h 作为固定模型参数。')])
d(C,'thermo','对温度应用链式法则',[
 l('沿用前面已得的 u，先对 x=βJ 求导。',r'u=-J\tanh x,\quad \frac{du}{dx}=-J\operatorname{sech}^2x','这一行还没有做温度求导。'),
 l('再用 x=J/(kBT) 求导并相乘。',r'\frac{dx}{dT}=-\frac{J}{k_BT^2},\quad\frac{du}{dT}=\frac{J^2}{k_BT^2}\operatorname{sech}^2x','每点热容是 du/dT；除以 kB 后便得到 x²sech²x。')])

C='26-transverse-ising'
g(C,'spectrum','把已算出的正常项和配对项代入二态谱，再化简三角函数。',[
 (r'g=h/J','无量纲横场；这里 J>0，讨论 h≥0。'),
 (r'\tau_i','粒子—空穴二分量空间的 Pauli 矩阵。'),
 (r'\epsilon_k','正的准粒子激发能；不是任意有限链的最低两态劈裂。')])
d(C,'spectrum','利用 Pauli 反对易求平方',[
 l('用已证二态谱通式，只计算两个系数的平方和。',r'\epsilon_k^2=(2J)^2[(g-\cos k)^2+\sin^2k]','非对角配对与正常项对应不同 Pauli 方向，所以交叉项为零。'),
 l('展开第一项，再合并 sin² 与 cos²。',r'(g-\cos k)^2+\sin^2k=g^2-2g\cos k+\cos^2k+\sin^2k=1+g^2-2g\cos k','g≥0 时最小值在 cosk=1；频率取非负根，故能隙带绝对值。')])

C='27-spin-chains'
g(C,'twospins','先求总自旋，再看反平行产品态为什么还不是最低本征态。',[
 (r'\mathbf S_i=\boldsymbol\sigma_i/2','本单元取 ℏ=1，每个自旋的平方为 3/4。'),
 (r'S_{\rm tot}=0,1','两个自旋 1/2 合成的 singlet 与 triplet 总自旋。')])
d(C,'twospins','由总自旋平方求 Heisenberg 谱',[
 l('先展开总自旋的平方，再把两个单自旋平方移项。',r'(\mathbf S_1+\mathbf S_2)^2=\mathbf S_1^2+\mathbf S_2^2+2\mathbf S_1\cdot\mathbf S_2','两个单自旋各贡献 3/4，因此总共减去 3/2。'),
 l('分别代入允许的总自旋值，最后乘 J 才得到能量。',r'S_{\rm tot}=0:\ \mathbf S_1\cdot\mathbf S_2=-3/4,\quad S_{\rm tot}=1:\ \mathbf S_1\cdot\mathbf S_2=1/4','反铁磁正 J 因而使 singlet 更低，能量差为 J。')])

C='28-ssh-boundaries'
g(C,'zero','沿用递推，算归一化与衰减长度，再估计两端杂化。',[
 (r'r=t_1/t_2','两跃迁的比，边界态要求 |r|<1。'),
 (r'C,\xi_{\rm edge}','首胞的振幅系数与以晶胞数计的振幅衰减长度。'),
 (r'N,\delta E','开链胞数与两端态的能量劈裂；δE=2min|E|。')])
d(C,'zero','用几何级数归一化',[
 l('先保留首胞振幅 C，按概率归一化而不是将振幅直接相加。',r'1=\sum_{j=1}^\infty|C|^2|r|^{2(j-1)}=\frac{|C|^2}{1-|r|^2}','对正实的整体相位选择，C=√(1−|r|²)。'),
 l('把幅度模写成指数衰减；对数两边相等。',r'|r|^{j-1}=e^{-(j-1)/\xi_{\rm edge}},\quad\ln|r|=-1/\xi_{\rm edge}','概率是幅度的平方，概率衰减长度是这里的 ξedge/2；不能混用。')])

C='29-kitaev-chain'
g(C,'bdg','通过实际展开粒子—空穴二次式，理解负空穴块、配对反对称性和 1/2。',[
 (r'h,D','正常态矩阵与反对称配对矩阵，Dᵀ=−D。'),
 (r'\Psi=(c_1,\ldots,c_L,c_1^\dagger,\ldots,c_L^\dagger)^T','先粒子后空穴的 Nambu 顺序。'),
 (r't,\Delta,\mu','实跃迁、最近邻配对和化学势；符号约定随本章哈密顿量固定。')])
d(C,'bdg','把粒子与空穴放入同一二次式',[
 l('先只展开负空穴块，用费米反对易把 c 放到 c† 后面。',r'\sum_{ij}c_i(-h_{ji})c_j^\dagger=-\operatorname{Tr}h+\sum_{ij}c_j^\dagger h_{ji}c_i','后一项重命名指标后等于正常块，因此两块合起来计数两次。'),
 l('正常项的双计数解释总二次式前的 1/2；配对两块互为厄米共轭。',r'H=\tfrac12\Psi^\dagger\mathcal H_{\rm BdG}\Psi+\tfrac12\operatorname{Tr}h','常数项加回来后，正常部分与原二次哈密顿量相同；冗余没有新增物理自由度。')])

C='30-hubbard-chain'
g(C,'dimer','在已知 singlet 块中代入精确二态谱，再量化大 U 近似的误差。',[
 (r't,U','单键跃迁与双占据代价；精确块求解不要求 t/U 小。'),
 (r'E_0,J_{\rm eff}=-E_0','基态能量与相对零能 triplet 的劈裂。'),
 (r'D_{\rm tot}=\sum_i\langle n_{i\uparrow}n_{i\downarrow}\rangle','两个格点的总双占据；不是每格点平均值。')])
d(C,'dimer','直接代入已证二态通式',[
 l('将已证通式中的三个输入逐个对应到当前矩阵。',r'\bar E=U/2,\quad[(E_1-E_2)/2]^2=U^2/4,\quad |v|^2=4t^2','因此根号为 √(U²/4+4t²)，不是 √(U²+4t²)。'),
 l('根号中提出 1/4 后取低根，triplet 仍为零。',r'E_0=\frac U2-\frac12\sqrt{U^2+16t^2},\quad J_{\rm eff}=0-E_0','只做当前模型的代入，不重新解二阶特征方程。')])
d(C,'dimer','只在 t/U 小时作展开',[
 l('先提出 U，标明平方根展开的小参数。',r'\sqrt{U^2+16t^2}=U\sqrt{1+x},\quad x=16t^2/U^2','此处取 U>0；U=0 可以用精确式，但不能用这个展开。'),
 l('代入二阶 Taylor 式，并将 U 项抵消。',r'J_{\rm eff}=\frac U2\left[\frac x2-\frac{x^2}{8}+O(x^3)\right]','第一项为 4t²/U，下一项为 −16t⁴/U³，因此首项会高估正的交换劈裂。')])
d(C,'dimer','先证明能量导数为何给双占据',[
 l('对期望能量使用乘积法则，态与算符都依赖 U。',r'\begin{aligned}\partial_UE_0={}&\langle\partial_U\psi|H|\psi\rangle\\&+\langle\psi|\partial_UH|\psi\rangle\\&+\langle\psi|H|\partial_U\psi\rangle\end{aligned}','不能只对 H 求导，必须先证明另外两项会相消。'),
 l('用本征方程把第一、三项中的 H 替换成 E₀。',r'\langle\partial_U\psi|H|\psi\rangle+\langle\psi|H|\partial_U\psi\rangle=E_0\partial_U\langle\psi|\psi\rangle=0','归一化对所有 U 成立，所以其导数为零。只剩所需的算符导数。')])

C='31-square-lattice'
g(C,'singularity','从鞍点的两种相反曲率出发，追踪 DOS 的对数积分。',[
 (r'q_x,q_y','相对鞍点的小波矢，本段取格距 a=1。'),
 (r'u=q_y+q_x,\ v=q_y-q_x','把双曲二次型变为乘积的临时变量。'),
 (r'\Lambda','局部展开的动量截止；局部推导不能确定完整能带的对数常数。')])
d(C,'singularity','变量替换把双曲面变乘积',[
 l('先写逆变换并计算面积元，避免漏掉 Jacobian。',r'q_y=(u+v)/2,\quad q_x=(u-v)/2,\quad dq_xdq_y=\tfrac12\,du\,dv','能量恰好变为 tuv；这里的比例号还没有固定全带归一化。'),
 l('对固定的非零 u，用 δ 函数的变量替换规则消去 v。',r'\delta(E-tuv)=\frac1{|tu|}\delta\left(v-\frac E{tu}\right)','因此留下 1/|u|；若把绝对值漏掉，不同象限会错误抵消。'),
 l('要求被选中的 v 仍落在局部截止内，得到积分下限。',r'|v|=\frac{|E|}{t|u|}<\Lambda\quad\Rightarrow\quad |u|>\frac{|E|}{t\Lambda}','把这个下限与上限 Λ 代入 ∫du/|u|，对数能量依赖就出现了。')])

C='32-honeycomb-graphene'
g(C,'dirac','用三条实际键的相位展开，亲自求出 Dirac 速度中的 3/2。',[
 (r'a=a_{\rm CC}','碳—碳键长，不是 √3a 的 Bravais 周期。'),
 (r'\mathbf q=\mathbf k-\mathbf K','以 K 谷为原点的小波矢，要求 |q|a≪1。'),
 (r'f(\mathbf k)','三条 A—B 键的相位和；能量还要乘跃迁 t。')])
d(C,'dirac','保留 q 的一阶项',[
 l('以 w 记一个三次单位根，三个键的 K 点相位为 1、w、w*。',r'w=e^{2\pi i/3},\quad w+w^*=-1,\quad w-w^*=i\sqrt3','零阶和已为零，因此线性项完全由带相位的键向量和决定。'),
 l('分别算该矢量和的 x、y 分量。',r'\sum_j e^{iK\cdot\delta_j}\delta_{jx}=\frac{\sqrt3a}{2}(w-w^*)=\frac{3ia}{2},\quad \sum_j e^{iK\cdot\delta_j}\delta_{jy}=-a+\frac a2(w+w^*)=-\frac{3a}{2}','x 分量是纯虚数，y 分量是实数，不能把两者相位丢掉。'),
 l('乘回指数展开带来的 i，再分别乘 q 的分量。',r'f(K+q)\simeq i\left(q_x\frac{3ia}{2}-q_y\frac{3a}{2}\right)','两个 i 相乘给 x 项的负号；结果再代入已知能量 ±t|f|。')])

C='33-ising-monte-carlo'
g(C,'metropolis','只计算被翻转自旋相连的键，再检查正反转移概率比。',[
 (r's_j=\pm1','待翻转的自旋，翻转后为 −sj。'),
 (r'\Delta E=E_{\rm new}-E_{\rm old}','新减旧的能量差；正值表示不利的升能更新。'),
 (r'A(\Delta E)','对称提议下的接受概率，不是最终平衡概率。')])
d(C,'metropolis','只保留翻转会改变的键',[
 l('先只看一条相邻键，分别写翻转前后的能量。',r'E_{\rm old}=-Js_js_\ell,\quad E_{\rm new}=+Js_js_\ell,\quad\Delta E_{\rm bond}=2Js_js_\ell','每条邻接键都要加一次；没有连接到 j 的键完全抵消。'),
 l('场项也同样做新减旧，最后把公共因子提出。',r'\Delta E_{\rm field}=hs_j-(-hs_j)=2hs_j','把所有邻居与这一项相加，就得到正文的局域 ΔE。')])
g(C,'statistics','先统一每点与总量归一化，再从协方差解释有效样本数。',[
 (r'N_s=L^2,\ e=H/N_s','格点数与每点能量；不是样本数。'),
 (r'N,\ O_i','时间序列长度与第 i 个样本的观测值。'),
 (r'\rho_O(t),\tau_{\rm int}','归一化自相关与本教程含 1/2 的积分自相关时间。')])
d(C,'statistics','样本均值方差包含非对角协方差',[
 l('样本均值是 N 项的和，方差必须包含所有成对协方差。',r'\operatorname{Var}(\bar O)=\frac1{N^2}\sum_{i,j=1}^N\operatorname{Cov}(O_i,O_j)','只有独立样本时，非对角项才为零。'),
 l('平稳序列中相同间隔有相同协方差；间隔 t 有 N−t 对。',r'\operatorname{Var}(\bar O)=\frac{\operatorname{Var}(O)}N\left[1+2\sum_{t=1}^{N-1}(1-t/N)\rho_O(t)\right]','2 来自 i 在 j 左边或右边的两种次序。'),
 l('当样本序列远长于相关时间，相关显著区内可取 1−t/N≈1。',r'1+2\sum_{t\ge1}\rho_O(t)=2\tau_{\rm int}','所以方差相当于只剩 N/(2τint) 个独立样本；完全独立时 τint=1/2，恰好 Neff=N。')])

C='34-xy-bkt'
g(C,'energy','直接使用前文已算好的能量和位置熵，只做当前自由能的组合。',[
 (r'q,\rho_s','整数绕数与长波刚度；不能把重整化刚度直接替换成裸 J。'),
 (r'L/a','样品边界尺度与芯尺度的无量纲比。')])
d(C,'energy','只做当前新的自由能组合与限制检查',[
 l('将前文结果代入 F=E−TS，先保留任意绕数。',r'F_v(q)=E_{\rm core}+[\pi\rho_s q^2-2k_BT]\ln(L/a)','能量随 q² 增大，因此先考虑最便宜的非零绕数 q=±1。'),
 l('对单位绕数，只比较共同对数前的能量与熵系数。',r'q^2=1:\quad \pi\rho_s-2k_BT=0\quad\Rightarrow\quad \rho_s=\frac{2k_BT}{\pi}','这一能熵平衡需与更小涡旋对的屏蔽联系，才形成长距离临界条件。')])

C='35-chern-models'
g(C,'curvature','调用已证两带曲率，只逐项计算当前 QWZ 模型的分子与闭隙质量。',[
 (r'\mathbf d=(\sin k_x,\sin k_y,m+\cos k_x+\cos k_y)','QWZ 的三分量，本段波矢和参数已无量纲化。'),
 (r'\Omega_-,C','下带曲率与其 BZ 积分；采用 A=i⟨u|∂u⟩。'),
 (r'm_i,\chi_i','各 Dirac 点的质量与局部速度 Jacobian 的符号。')])
d(C,'curvature','使用第 20 章已证曲率，只计算 QWZ 的新分子',[
 l('先分别求两条导数，再按叉乘定义算三个分量。',r'\partial_x\mathbf d\times\partial_y\mathbf d=(\sin k_x\cos k_y,\ \cos k_x\sin k_y,\ \cos k_x\cos k_y)','这一行只计算当前模型的新输入；通用曲率恒等式已在前文证明。'),
 l('与 d 点乘，先不急着化简，确保三项都保留。',r'\begin{aligned}\mathbf d\cdot(\partial_x\mathbf d\times\partial_y\mathbf d)={}&\sin^2k_x\cos k_y\\&+\cos k_x\sin^2k_y\\&+(m+\cos k_x+\cos k_y)\cos k_x\cos k_y\end{aligned}','分别将含 sin² 与 cos² 的同轴项合并，利用平方和为 1，只剩 coskx+cosky+mcoskxcosky。')])
g(C,'links','从相邻态内积的小步长展开确定离散曲率的符号。',[
 (r'U_\mu(\mathbf k)','沿网格边的归一化内积，只保留相位。'),
 (r'W,\operatorname{Arg}W','有向小方格的闭环乘积与其主值辐角。'),
 (r'\delta k_x,\delta k_y','正的网格步长；闭环方向与 Berry 联络约定共同决定符号。')])
d(C,'links','展开小步长确定符号',[
 l('将终点态对步长展开到一阶，再使用 A 的定义。',r'\begin{aligned}\langle u(k)|u(k+\delta k_\mu)\rangle&=1+\delta k_\mu\langle u|\partial_\mu u\rangle+\cdots\\&=1-iA_\mu\delta k_\mu+\cdots\end{aligned}','因此正向链变量积累的是 −Aδk，相反方向的逆元改变其符号。'),
 l('把四条边的相位相加，常数项抵消，保留跨边的导数差。',r'\operatorname{Arg}W\simeq-(\partial_xA_y-\partial_yA_x)\delta k_x\delta k_y=-\Omega_{xy}\delta k_x\delta k_y','所以总辐角要先取负号，再除 2π，才与当前连续曲率约定相同。')])
