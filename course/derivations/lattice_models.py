from . import add,bind,step as s

C='31-square-lattice'
add(C,'band','方格跃迁、速度和半填充费米线','单轨道、每自旋独立，格距 a；最近邻 −t、四条对角次近邻 −t′。',[
 s('分别把四条键相位相加','±x、±y 各给两倍余弦；对角位移 (±a,±a) 的四项按 x、y 因式分解。',r'E(\mathbf k)=-2t(\cos k_xa+\cos k_ya)-4t^{\prime}\cos k_xa\cos k_ya'),
 s('在已有速度与质量公式中换入新色散','第 10 章已证明 v=∇kE/ℏ、质量逆张量为 Hessian/ℏ²。这里只对上一行的二维 E 求导：∂kx cos(kxa)=−a sin(kxa)；t′=0 的 Γ 点两轴曲率均为 2ta²。',r'v_x=\frac a\hbar[2t\sin k_xa+4t^{\prime}\sin k_xa\cos k_ya],\quad m^*_{\Gamma,t^{\prime}=0}=\frac{\hbar^2}{2ta^2}'),
 s('用粒子空穴对称确定零场半填充','t′=0 时 Q=(π/a,π/a) 使 E(k+Q)=−E(k)，所以正负能态一一配对、μ=0；coskx a+cosky a=0 给菱形费米线。',r'E(\mathbf k+\mathbf Q)=-E(\mathbf k)\quad(t^{\prime}=0)')],
 't′ 项在 k→k+Q 不变，破坏上述嵌套，半填充 μ 不能继续直接设零。鞍点能量为 4t′，需与实际 μ 比较。')
add(C,'singularity','二维鞍点为何给对数 DOS 峰','取 t′=0，a=1，E 接近 (π,0)、(0,π) 的鞍点；DOS 按每胞每自旋归一。',[
 s('在鞍点展开而不在带底展开','cos(π+qx)≈−1+qx²/2、cosqy≈1−qy²/2，两曲率符号相反。',r'E(\pi+q_x,q_y)\simeq t(q_y^2-q_x^2)'),
 s('变量替换把双曲面变乘积','设 u=qy+qx、v=qy−qx，E=tuv，Jacobian 为 1/2。对 v 积分 δ(E−tuv) 给 1/(t|u|)。',r'D_{\rm saddle}(E)\propto\int du\,dv\,\delta(E-tuv)\propto\frac1t\int_{|E|/(t\Lambda)}^\Lambda\frac{du}{|u|}'),
 s('累计两个不等价鞍点','上下界比值产生 ln(tΛ²/|E|)，两个鞍点给每胞每自旋的首阶系数 1/(2π²t)；对数内常数由完整带而非局部展开决定。',r'D(E)\sim\frac1{2\pi^2t}\ln\frac{c\,t}{|E|},\quad\int_{-\epsilon}^{\epsilon}D(E)dE<\infty')],
 '局部推导不固定 c；完整最近邻方格积分给 c=16。对数奇点可积，有限 k 网格与能量分箱会把峰变成有限高度，峰高不直接是相变。')
add(C,'histogram','DOS 的分箱归一化与网格误差','均匀 Nk 点 BZ 网格，单带每自旋，箱宽 ΔE。',[
 s('先定义离散经验态密度','每个 k 点代表 1/Nk 个每胞态，δ 函数的总积分为 1。',r'D_{N_k}(E)=\frac1{N_k}\sum_k\delta(E-E_k),\quad\int D_{N_k}dE=1'),
 s('用箱平均替代 δ','箱内 Nk,b 个能量平均分到宽 ΔE，所以高度为 Nk,b/(NkΔE)。所有箱高度乘宽度相加仍为 1。',r'D_b=\frac{N_{k,b}}{N_k\Delta E},\qquad\sum_bD_b\Delta E=1'),
 s('网格和箱宽必须一起收敛','只减小箱宽而不加密 k 网格会让空箱和尖峰增加。先保持物理区间，比较加密网格后的积分、峰位置与平滑区曲线。',r'\Delta k\sim2\pi/(aN_{\rm side}),\quad\Delta E_{\rm sampled}\sim|\nabla_kE|\Delta k')],
 '式中能量步长仅是非驻点估计，鞍点需二阶展开。图中 DOS 若含自旋，积分应为 2，不能混用两种归一化。')
bind(C,['band','band','singularity','band','histogram'],'band')

C='32-honeycomb-graphene'
add(C,'bonds','蜂窝几何、两带与胞规范','键长 a=aCC，δ₁=a(0,−1)、δ₂=a(√3/2,1/2)、δ₃=a(−√3/2,1/2)，最近邻跃迁 −t。',[
 s('以两条同子格位移建立胞','a₁=δ₂−δ₁、a₂=δ₃−δ₁，长度都是 √3a；因此键长不能直接当 Bravais 周期。',r'|\mathbf a_1|=|\mathbf a_2|=\sqrt3a,\quad A_c=3\sqrt3a^2/2'),
 s('实际求键相位和，再引用二态谱','按第 10 章投影，每根 A→B 键贡献 −teⁱᵏ·δ，三项相加定义 f。新增交错势使对角为 ±M；第 02 章通式代入 E₁=M、E₂=−M、v=−tf，即得两带，不必重复解行列式。',r'f(\mathbf k)=\sum_{j=1}^3e^{i\mathbf k\cdot\boldsymbol\delta_j},\quad H=\begin{pmatrix}M&-tf\\-tf^*&-M\end{pmatrix},\quad E_\pm=\pm\sqrt{M^2+t^2|f|^2}'),
 s('将胞内位置相位移入基底','f=eⁱᵏ·δ¹[1+eⁱᵏ·ᵃ¹+eⁱᵏ·ᵃ²]，乘一个子格相位相当于酉变换，不改 E；跨 BZ 边界的波函数需同一周期规范。',r'f_{\rm cell}=e^{-i\mathbf k\cdot\boldsymbol\delta_1}f,\quad H_{\rm cell}=U^\dagger(\mathbf k)H_{\rm bond}U(\mathbf k)')],
 '能量可在两规范中直接比较；Berry 联络含基底随 k 的变化，离散拓扑算法不能在边界随意混用两套本征向量。')
add(C,'dirac','在 K 点展开，不直接记忆 Dirac 速度','上述 δ 向量，K=(4π/(3√3a),0)，|q|a≪1。',[
 s('先证明该点的三振幅相消','三相位是 1、eⁱ²π⁄³、e⁻ⁱ²π⁄³，和为零，故 M=0 时该点两带接触。',r'f(K)=1+e^{2\pi i/3}+e^{-2\pi i/3}=0'),
 s('保留 q 的一阶项','展开每个 eⁱq·δ≈1+iq·δ。加权矢量和的 x 分量为 i3a/2、y 为 −3a/2。',r'f(K+q)\simeq i\sum_j e^{iK\cdot\delta_j}(q\cdot\delta_j)=-\frac{3a}{2}(q_x+iq_y)'),
 s('从能量斜率识别速度','M=0 时 E±≈±(3ta/2)|q|=±ℏvF|q|；M≠0 的最小能隙为 2|M|。',r'v_F=3ta/(2\hbar),\quad E_\pm\simeq\pm\sqrt{M^2+\hbar^2v_F^2q^2}')],
 't=2.7 eV、a=0.142 nm 得 vF≈8.74×10⁵ m/s。这是锥顶局部斜率，不在整个 BZ 使用线性色散。')
add(C,'valleys','两个有隙 Dirac 谷为何仍可 C=0','两带蜂窝模型、填满下带，采用 A=i⟨u|∇u⟩；保留两个谷。',[
 s('另一个谷的线性化有相反手征性','K′=−K，时间反演使动量反向、复相位共轭；两个谷的速度 Jacobian 符号相反。',r'\chi_K=-\chi_{K^{\prime}}'),
 s('把谷向量代入已证两带曲率，再积分','第 20 章已由投影算符证明两带曲率。对 d=(vxqx,vyqy,m) 计算 ∂qxd×∂qyd=(0,0,vxvy)，故分子为 mvxvy。以 px=|vx|qx、py=|vy|qy 换元，速度模被面积元抵消，符号 χ=sgn(vxvy) 留下；径向积分用 ∫₀∞p dp/(m²+p²)³⁄²=1/|m|，得到半整数贡献。',r'\Omega_-=\frac{mv_xv_y}{2(m^2+v_x^2q_x^2+v_y^2q_y^2)^{3/2}},\quad C_{\rm cone}=\frac{\chi m}{2}\int_0^\infty\frac{p\,dp}{(m^2+p^2)^{3/2}}=\frac\chi2\operatorname{sgn}m'),
 s('相同质量与相反质量分别求和','交错势给两谷相同 M，所以半整数抵消；Haldane 项给相反的质量修正，才可能使两个贡献同号。',r'C=\tfrac12[\operatorname{sgn}(m_{K^{\prime}})-\operatorname{sgn}(m_K)]\quad(\text{本教程的谷向约定})')],
 'Dirac 近似可靠地给出相界处 C 的变化；绝对整数仍由完整晶格正则化确定。开隙本身不足以判定 Chern 相。',depends=['35-chern-models/curvature','35-chern-models/haldane'],refs=['graphene'])
bind(C,['bonds','bonds','dirac','valleys','bonds'],'dirac')

C='33-ising-monte-carlo'
add(C,'critical','二维 Ising 的精确临界温度从何而来','无限方格、各向同性 J>0、h=0，K=J/(kBT)；不是平均场或有限 Monte Carlo 拟合的结果。',[
 s('行间转移矩阵定义对偶耦合','一根行间键的矩阵 exp(Kss′) 可写成常数乘 exp(K*σx)。比较对角与非对角比值得 e⁻²ᴷ*=tanhK，因此 sinh2K sinh2K*=1。',r'\begin{pmatrix}e^K&e^{-K}\\e^{-K}&e^K\end{pmatrix}=\sqrt{2\sinh2K}\,e^{K^*\sigma_x},\quad K^*=-\tfrac12\ln\tanh K'),
 s('明确使用行转移矩阵的精确谱','整行是横向 exp(KΣσzσz) 与纵向 exp(K*Σσx) 的乘积。JW 后每个动量块给双曲角 γq；此谱分解是 Onsager—Kaufman 解的关键输入。',r'\cosh\gamma_q=\cosh2K^*\cosh2K-\sinh2K^*\sinh2K\cos q'),
 s('找谱何时触及零','q=0 时 γ₀=2|K*−K|，仅 K=K* 闭合。结合对偶关系解 sinh2Kc=1，再解二次方程得到 exp(2Kc)=1+√2。',r'K_c=\tfrac12\ln(1+\sqrt2),\qquad k_BT_c=\frac{2J}{\ln(1+\sqrt2)}\simeq2.269185J'),
 s('把谱零点与热力学奇点联系','最大本征值的每点对数是 γq 的积分。近临界、小 q 时 γq≈√[4(K*−K)²+q²]，积分的非解析项为 (K−Kc)²ln|K−Kc|，两次温度导数给对数热容峰。',r'-\beta f=\tfrac12\ln(2\sinh2K)+\frac1{2\pi}\int_0^\pi\gamma_q\,dq')],
 '仅凭“自对偶”不能独立证明唯一相变；这里同时使用精确转移谱及自由能表达。非零 h 的一般精确解不由这些式子给出。',kind='精确谱的应用与临界展开',refs=['onsager','tfim'])
add(C,'magnetization','二维 Ising 的 1/8 指数：定理怎样落到计算上','h=0、T<Tc；取有序相的对角远距关联，k=[sinh(2K)]⁻²<1。',[
 s('把长程自旋关联写为行列式','精确转移态是 Gaussian 费米态，自旋字符串经 Wick 收缩得到 Toeplitz 行列式 det[aᵢ₋ⱼ]；这是精确解提供的关联表示，不能从独立自旋近似得到。',r'a_n=\frac1{2\pi}\int_0^{2\pi}a(e^{i\theta})e^{-in\theta}d\theta,\quad a(z)=\left(\frac{1-kz^{-1}}{1-kz}\right)^{1/2}'),
 s('展开 log 符号的 Fourier 系数','因 k<1，log(1−kz)=−Σn kⁿzⁿ/n 收敛；选择连续平方根后 c₀=0，cn=kⁿ/(2n)、c−n=−kⁿ/(2n)。',r'\log a(z)=\tfrac12\sum_{n\ge1}\frac{k^n}{n}(z^n-z^{-n})'),
 s('写出所用强 Szegő 定理并代入','对非零、零绕数、足够光滑且 Σ|n||cn|²<∞ 的符号，detTᵣ(a)e⁻ʳᶜ⁰→exp(Σn≥1 ncnc−n)。这里 k<1 满足条件，代入几何对数和。',r'\lim_{r\to\infty}\det T_r=\exp\left[-\frac14\sum_{n\ge1}\frac{k^{2n}}n\right]=(1-k^2)^{1/4}'),
 s('远距关联给磁化的平方','选定纯有序态的聚类性质使远距关联趋于 M²，取正平方根恢复自发磁化的大小。',r'M=(1-k^2)^{1/8}=[1-\sinh^{-4}(2K)]^{1/8}\quad(T<T_c)')],
 'T→Tc⁻ 时 1−k² 与 Tc−T 线性，故指数为 1/8；k=1 时平滑定理不再适用。这里完整展示定理代入运算，并未重新证明 Wick 行列式表示或强 Szegő 定理本身，证明与原始结果见所附资料。',kind='数学定理应用',refs=['yang','toeplitz'])
add(C,'metropolis','局域能量差与详细平衡为何产生正确分布','单点翻转等概率提议；J、h 固定，目标 π(s)∝exp(−βH)。',[
 s('只保留翻转会改变的键','sj→−sj，使每条相邻 −Jsjsℓ 改变 2Jsjsℓ，场项改 2hsj；其他键抵消。',r'\Delta E=2s_j\left(J\sum_{\ell\in\rm nn(j)}s_\ell+h\right)'),
 s('要求正反转移概率之比等于权重比','对称提议下只需 A(ΔE)/A(−ΔE)=e⁻ᵝΔᴱ，Metropolis 的 min(1,e⁻ᵝΔᴱ) 正好满足。',r'\pi(s)P(s\to s^{\prime})=\pi(s^{\prime})P(s^{\prime}\to s)'),
 s('从逐点更新到整轮','每个局域核保持 π，按顺序复合仍保持 π，即使整轮不必满足同一详细平衡。偶边长周期方格的棋盘子格内不相邻，可条件独立更新；奇边长环绕会破坏该条件。',r'\pi P_1=\pi,\ \pi P_2=\pi\Rightarrow\pi P_1P_2=\pi')],
 '还需遍历性和足够平衡化；极低温更新慢不等于算法目标分布改变。小系统全枚举按同一键计数，逐项核对能量与权重。')
add(C,'statistics','涨落热容、有效样本数与有限尺寸磁化','平衡采样 N 个序列值，格点数记为 Ns=L²；热容用总能量 H，每点能量 e=H/Ns。',[
 s('引用涨落公式，补齐每点归一化','第 03 章已由正则配分函数证明 Cᵥ=Var(H)/(kBT²)。这里不重求 β 导数；只将 H=Ns e 代入，所以 Var(H)=Ns²Var(e)，除以 Ns kB 后得到模拟图中每点热容的无量纲形式。',r'\frac{C_V}{N_sk_B}=\frac{N_s(\langle e^2\rangle-\langle e\rangle^2)}{(k_BT)^2}'),
 s('样本均值方差包含非对角协方差','Σi,jCov(Oi,Oj)/N²，平稳序列将相同间隔合并；N 远大于关联时间后得 2τint/N 因子。',r'\tau_{\rm int}=\tfrac12+\sum_{t\ge1}\rho_O(t),\quad\operatorname{Var}(\bar O)\simeq\frac{2\tau_{\rm int}}N\operatorname{Var}(O),\quad N_{\rm eff}=N/(2\tau_{\rm int})'),
 s('有限零场的符号翻转使 ⟨m⟩=0','两磁化方向权重相等，故看 |m| 或 m² 以及尺寸依赖。独立高温自旋有 ⟨m²⟩=1/L²，因此有限 |m| 的背景约为 1/L，不是热力学自发序。',r'm=L^{-2}\sum_js_j,\quad\langle m^2\rangle_{T\to\infty}=L^{-2}')],
 'N=10000、τint=25 时 Neff≈200。误差应按所测观测量估 τint，并用长于关联时间的分块或 jackknife 处理非线性比值；临界附近需增加平衡与采样长度。')
bind(C,[['critical','magnetization'],'metropolis','statistics','statistics','metropolis'],'statistics')

C='34-xy-bkt'
add(C,'gradient','XY 的梯度能与绕数来自哪里','经典平面角 θj，H=−JΣcos(θi−θj)，二维正方格，缓变且无涡芯区域。',[
 s('先对小角差展开余弦','cosδθ≈1−δθ²/2，删去常数地面能。沿每轴 δθ≈a∂θ，每胞面积 a²，二者约掉。',r'H-H_0\simeq\frac J2\sum_{\langle ij\rangle}(\theta_i-\theta_j)^2\to\frac{\rho_s^{(0)}}2\int d^2r(\nabla\theta)^2,\quad\rho_s^{(0)}=J'),
 s('角变量按 2π 等价','每条有向键先把相位差折回 [−π,π)；绕闭合格元求和，未折回的差分总和为零，所以折回后的总和一定为 2π 整数。',r'q_p=\frac1{2\pi}\sum_{(ij)\in\partial p}\operatorname{wrap}(\theta_j-\theta_i)\in\mathbb Z'),
 s('涡芯不能使用小角展开','圈外 θ=qϕ 满足绕行条件，但原点梯度发散；以格距为 cutoff 的涡芯能必须用原晶格或更细模型决定。',r'\oint\nabla\theta\cdot d\mathbf l=2\pi q,\quad|\nabla\theta|=|q|/r')],
 '周期边界通常要求净绕数与边界扭转一致；指定一对涡旋的相位图是构型计算，未自动提供热平衡涡旋密度。')
add(C,'rg','从涡旋对屏蔽到 BKT 的刚度跃变','稀疏中性涡旋气体，K=ρs/(kBT)，y 为按标准 Coulomb 气体约定定义的无量纲涡芯 fugacity。',[
 s('单涡旋重标度比较面积熵与能量','长度 cutoff a→aeᵈℓ，每个涡旋可用位置数缩放 e²ᵈℓ，而对数自能权重缩放 e⁻πᴷᵈℓ，因此 y 的线性流为 (2−πK)y。',r'\frac{dy}{d\ell}=(2-\pi K)y+O(y^3)'),
 s('小偶极涡旋对会屏蔽刚度','对尺寸介于 a 与 aeᵈℓ 的正负对求取向极化，二阶 fugacity 使逆刚度增加；标准 y 归一给 4π³ 系数，改定义 y 会改该系数。',r'\frac{dK^{-1}}{d\ell}=4\pi^3y^2+O(y^4)'),
 s('在长程固定线判断增殖阈值','低温 y→0 留有限 KR；阈值满足 2−πKR=0，于是重整化刚度在临界点为 2/π。代回 Gaussian 指数得到 ηc=1/4。',r'\rho_s(T_c^-)=\frac{2k_BT_c}\pi,\quad\eta_c=\frac1{2\pi K_R}=\tfrac14'),
 s('临界上方的长度不是普通幂律','在 K≈2/π 附近令 x=2−πK、Y=4πy，最低阶流为 ẋ≈Y²、Ẏ=xY，故 x²−Y² 近似不变；离临界轨道距离∝T−Tc，流到强耦合的 ℓ*∝1/√(T−Tc)，长度为 aeℓ*。',r'\xi\sim a\exp\left[\frac b{\sqrt{T/T_c-1}}\right]\quad(T\to T_c^+)')],
 '第二式来自涡旋偶极积分的一阶 RG，省略的高阶项在 y 大时不可控；b 非普适。裸 J 不能直接替代长距离刚度决定精确 Tc。',kind='尺度推导与稀涡旋近似',refs=['field'],depends=['21-low-dimensional/vortex','21-low-dimensional/phasefluctuation'])
add(C,'evidence','一张涡旋图能检验哪些公式','现有数值生成指定角度构型，扫描几何参数并计算键能和格元绕数，不是热平衡 Monte Carlo。',[
 s('用离散定义复算绕数','将同一构型的每条键角差 wrap 后求环和，检查整数性以及目标涡芯位置；也检查边界对应的总绕数约束。',r'\epsilon_q=\max_p|q_p-\operatorname{round}q_p|'),
 s('用原始余弦能与梯度能比较','远离涡芯，小角近似误差为 Jδθ⁴/24 的量级。比较能量随尺寸或涡对间距的对数趋势时，应扣除背景并说明边界。',r'1-\cos\delta\theta=\tfrac12\delta\theta^2-\tfrac1{24}\delta\theta^4+O(\delta\theta^6)'),
 s('温度结论需要另一类数据','若要数值确定 BKT 温度，须采样平衡分布、估刚度与误差、扫多个尺寸，并与 RG 有限尺寸标度比较；指定构型没有这些输入。',r'\langle O\rangle_T=Z^{-1}\int\prod_jd\theta_j\,O[\theta]e^{-\beta H[\theta]}')],
 '图像支持绕数和该构型能量的计算；普适跃变来自上一推导，不宣称已被本构型图数值测出。',kind='数值证据边界')
add(C,'energy','XY 单涡旋对数能量与位置熵的积分','绕数 q 的指定构型；平面尺寸 L、涡芯 a，使用长波刚度 ρs。',[
 s('沿用第 21 章积分，说明当前几何怎样代入','该章已用极坐标面积元和 |∇θ|=|q|/r 得到对数能量与位置熵；此处 L 是边界尺度、a 是涡芯尺度，ρs 是长波刚度。圆形改方形只改变非对数的边界常数，指定晶格构型的芯能仍要另算。',r'E_v=E_{\rm core}+\pi\rho_s q^2\ln(L/a),\quad S_v=2k_B\ln(L/a)'),
 s('只做当前新的自由能组合与限制检查','将已有 E、S 代入定义 F=E−TS；q² 使单位绕数最便宜。对 q=±1 合并同一个 ln(L/a) 的系数，得到下式。临界判据中的刚度须含更小涡旋对的屏蔽，不能直接用裸 J。',r'F_v=E_{\rm core}+(\pi\rho_s-2k_BT)\ln(L/a)')],
 '圆形边界只固定这一渐近对数，涡芯与边界贡献改变常数项。周期系统需中和总涡量，单涡旋计算用于能标估计而非周期平衡构型。',depends=['34-xy-bkt/rg'])
bind(C,['gradient','gradient','energy','evidence','rg'],'gradient')

C='35-chern-models'
add(C,'curvature','两带曲率与 QWZ 分段 Chern 数','H=d·σ，下带占据，|d|>0，A=i⟨u−|∇u−⟩；能量整体平移不影响本征态。',[
 s('使用第 20 章已证曲率，只计算 QWZ 的新分子','沿用下带、A=i⟨u|∇u⟩ 的通式，不再重证投影算符恒等式。当前 d=(sin kx,sin ky,m+coskx+cosky)，两导数分别为 (coskx,0,−sinkx)、(0,cosky,−sinky)；叉乘后点乘 d，化简得到 coskx+cosky+mcoskxcosky。',r'\Omega_-=\frac{\cos k_x+\cos k_y+m\cos k_x\cos k_y}{2[\sin^2k_x+\sin^2k_y+(m+\cos k_x+\cos k_y)^2]^{3/2}}'),
 s('QWZ 只会在四个 Dirac 点闭隙','dx=sin kx、dy=sin ky 要同时为零；dz=m+coskx+cosky 给质量 m+2、m、m、m−2，速度手征依次 +、−、−、+。',r'\{m_i\}=(m+2,m,m,m-2),\quad\{\chi_i\}=(+1,-1,-1,+1)'),
 s('逐锥积分并以大质量平庸极限定标','单锥径向积分为 χsgn(m)/2，把四项相加；m>2 时 d 不包围原点、C=0 固定整体常数。',r'C=\tfrac12[\operatorname{sgn}(m+2)-2\operatorname{sgn}m+\operatorname{sgn}(m-2)]=\begin{cases}1&-2<m<0,\\-1&0<m<2,\\0&|m|>2.\end{cases}')],
 'm=−2、0、2 闭隙，不定义占据带有隙 C。换 Berry 约定会整体反号；本教程数值与此符号统一。',refs=['qwz'])
add(C,'links','离散链变量为何规范不变，为什么有负号','孤立占据带，周期且一致的胞规范，网格相邻态内积非零。',[
 s('对相邻态的内积归一化','Uμ(k)=⟨u(k)|u(k+δμ)⟩/|…| 仅取相位；规范变换使它多一个起点与终点相位差。',r'U_\mu(k)\to e^{i[\chi(k+\delta_\mu)-\chi(k)]}U_\mu(k)'),
 s('沿一个小方格乘链变量','正向两条和反向两条的端点相位全部抵消，所以 Wilson 小环的辐角规范不变。',r'W(k)=U_x(k)U_y(k+\delta_x)U_x(k+\delta_y)^{-1}U_y(k)^{-1}'),
 s('展开小步长确定符号','内积=1+δk⟨u|∂u⟩≈e⁻ⁱᴬδᵏ，故 argW≈−Ωδkxδky；总相位的负值除 2π 才与本教程 A 约定一致。',r'C_{\rm FHS}=-\frac1{2\pi}\sum_k\operatorname{Arg}W(k)'),
 s('整数性不是网格足够细的证明','周期格上内部链相位相消，只余 2π 分支整数。若每格真实通量过大或接近闭隙，主值折回可丢失通量，粗网格会给错误整数。',r'|\Phi_{\rm plaquette}|<\pi\quad\text{是需检查的分辨条件之一}')],
 '应同时加密网格、检查最小带隙与最小内积，并对照解析相图或独立曲率积分。整数偏差很小只说明离散构造自洽。',refs=['fhs'])
add(C,'haldane','Haldane 两谷质量与相界的逐项来源','蜂窝 δ 与第 32 章相同，定向次近邻 bj=(δ₂−δ₃,δ₃−δ₁,δ₁−δ₂)，胞规范固定。',[
 s('把复次近邻跃迁拆实部与虚部','一对子格内反向键的和产生 cos 与 sin；实部同号为 d₀I，虚部在两子格反号进入 dz。',r'd_0=2t_2\cos\phi\sum_j\cos(k\cdot b_j),\quad d_z=M-2t_2\sin\phi\sum_j\sin(k\cdot b_j)'),
 s('实际代入 K 和 K′','K=(4π/(3√3a),0) 处三个 sin 都是 −√3/2，K′ 符号反转，所以质量修正为 ±3√3t₂sinφ。',r'm_K=M+3\sqrt3t_2\sin\phi,\quad m_{K^{\prime}}=M-3\sqrt3t_2\sin\phi'),
 s('只把新质量代入已证两谷结论','第 32 章已经得到同一谷向约定的 C=½[sgn(mK′)−sgn(mK)]。把上一行两个质量代入；它们异号等价于其乘积 M²−27t₂²sin²φ<0，开方即相区不等式。等号处有谷闭隙，不能继续定义孤立下带的有隙 C。',r'C=\tfrac12[\operatorname{sgn}(m_{K^{\prime}})-\operatorname{sgn}(m_K)],\quad|M|<3\sqrt3|t_2\sin\phi|\ \Rightarrow\ |C|=1')],
 'd₀ 不改本征向量与单带 C，却可影响全局间接能隙；要称半填充绝缘体还需检查两带间是否有能量重叠。φ=0 的时间反演对称极限不给 Chern 相。',refs=['haldane','graphene'])
add(C,'edge','条带矩阵与边缘传播的联系','沿 x 周期、y 开放；先讨论 QWZ，再用界面 Dirac 理论解释边模。',[
 s('对 ky 做逆 Fourier 读出层间跃迁','sin ky=(eⁱᵏʸ−e⁻ⁱᵏʸ)/(2i)、cosky=(eⁱᵏʸ+e⁻ⁱᵏʸ)/2，故现场块及相邻层块直接可写。',r'A(k_x)=\sin k_x\sigma_x+(m+\cos k_x)\sigma_z,\quad T_y=\tfrac12\sigma_z+\tfrac1{2i}\sigma_y'),
 s('用质量变号边界寻找零能解','连续近似 H=vkxσx−ivσy∂y+M(y)σz。令 kx=0，乘 σy 得 ∂yψ=(M/v)σxψ，选择能在界面两侧均衰减的 σx 本征态。',r'\psi_s(y)\propto\exp\left[s\int^y\frac{M(y^{\prime})}{v}dy^{\prime}\right]|\sigma_x=s\rangle'),
 s('再放回沿边界动量','零模中期望 σx=s，所以沿边色散 E=s v kx。另一侧界面的质量梯度相反，选中的 s 也相反，故两边沿同一坐标的速度相反。',r'E_{\rm edge}(k_x)=s v k_x')],
 '此处 v 的单位为能量×长度，物理速度为 v/ℏ。Dirac 推导说明一个质量变号的局部机制；一般体边对应的净手性数需完整有隙拓扑定理，条带有限宽还会有两边杂化。',depends=['35-chern-models/curvature'],refs=['topo'])
bind(C,['curvature','links',['curvature','edge'],'haldane','links'],'curvature')
