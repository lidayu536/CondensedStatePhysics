from . import add,bind,step as s

C='00-orientation'
add(C,'scales','热能、有效自由度与近似的来源','先指定实验的温度、长度与观测量；不从能标比值独立推断所有材料性质。',[
 s('从正则权重比较两个能级','能差 E 的相对热权重来自正则分布，配分函数在比值中抵消。',r'P_1/P_0=e^{-\beta(E_1-E_0)}=e^{-E/(k_BT)}'),
 s('把温度转成能量','用 kB 将 K 换为 eV，室温热能约 0.02585 eV；E=1 eV 对应比值约 38.68。',r'k_BT=(8.61733\times10^{-5}\ {\rm eV/K})(300\ {\rm K})=0.025852\ {\rm eV}'),
 s('冻结高能自由度的条件','若热能与外部探针能量都远小于激发代价，真实高能占据受抑制；虚跃迁仍可修正低能参数，因此冻结不等于把一切影响删光。',r'E_{\rm probe},k_BT\ll\Delta_{\rm high},\qquad\delta E_{\rm low}\sim |V|^2/\Delta_{\rm high}')],
 '指数必须无量纲。相对 Boltzmann 权重不是任意电子态的绝对占据；后者还受化学势和泡利统计约束。',refs=['stat'])
add(C,'question','由目标观测量决定模型的保留项','这是建模方法与适用性判断，不是对所有材料采用同一近似的定理。',[
 s('热容从平衡能量定义','固定体积后改变温度，热容考察平均能量变化；无需先指定样品电极。',r'C_V=(\partial U/\partial T)_V'),
 s('电阻还要求电流衰减','在最简 Drude 模型中，τ 决定稳态电流；相同能谱未必给相同 τ。',r'\sigma=ne^2\tau/m,\qquad R=\ell/(\sigma A)'),
 s('形成可复查的学习流程','先写自由度、保留项和边界，再计算状态与观测，最后和解析极限或实验比较。每章练习和参数探索分别检查这条链上的环节。',r'\text{自由度与假设}\ \longrightarrow H\ \longrightarrow\text{状态}\ \longrightarrow\text{观测量}')],
 '导线变长改变 R，不改变相同材料条件下的 σ。模型条件是结论的一部分。',kind='建模依据',depends=['12-transport/drude'])
bind(C,['question','scales','question','question'],'scales')

C='01-math'
add(C,'eigen','本征值、正交性与二态矩阵','有限维厄米矩阵；内积为复共轭内积。',[
 s('从不混合的方向定义本征态','A 作用后若向量方向不变，只乘一个标量，就得到本征方程；非零解要求矩阵不可逆。',r'A v=\lambda v,\quad(A-\lambda I)v=0\Rightarrow\det(A-\lambda I)=0'),
 s('厄米性约束本征值与内积','左乘本征态并取共轭得 λ 为实数；对两个不同本征值重复同一运算得正交。',r'(\lambda_n-\lambda_m)\langle v_m|v_n\rangle=0'),
 s('对两格点实际计算','行列式给 (ε₀−E)²−t²=0；代回得到对称和反对称向量，各自除以 √2。',r'E_\pm=\varepsilon_0\pm t,\quad v_s=(1,1)^T/\sqrt2,\quad E_s=\varepsilon_0-t')],
 '两能量和等于矩阵迹、乘积等于行列式。t 的符号决定哪一个组合更低。')
add(C,'complex','复相位与模平方从哪里来','复数代数；将概率解释另作为量子力学的 Born 规则。',[
 s('用幂级数推 Euler 关系','把指数级数中偶数项与奇数项分开，分别识别为 cos 与 i sin。',r'e^{i\theta}=\sum_{n=0}^\infty\frac{(i\theta)^n}{n!}=\cos\theta+i\sin\theta'),
 s('复共轭相乘消除整体相位','写 z=re^{iθ}，共轭为 re⁻ⁱᶿ，乘积恰为 r²。',r'z^*z=r^2,\quad|e^{i\alpha}z|^2=|z|^2'),
 s('相对相位仍进入干涉','两个振幅先加再取模平方，交叉项取决于相对相位差。',r'|z_1+z_2|^2=|z_1|^2+|z_2|^2+2\operatorname{Re}(z_1^*z_2)')],
 '整体相位不可由概率检测，不表示相对相位不影响结果。',kind='数学恒等式')
add(C,'fourier','周期量子化、正交与傅里叶归一化','N 个等距格点、周期边界；每胞先只取一个分量。',[
 s('从绕环一周相位量子化','eⁱᵏᴺᵃ 必须为 1，故 k=2πm/(Na)。m 与 m+N 在所有格点相位相同，只需取 N 个值。',r'k_m=2\pi m/(Na),\quad m=0,\ldots,N-1'),
 s('求有限几何级数','令 z=eⁱ⁽ᵏ⁻ᵏ′⁾ᵃ；不同允许 k 时 zᴺ=1、z≠1，所以和为零，相同时为 N。',r'\sum_{j=0}^{N-1}z^j=\frac{1-z^N}{1-z}\Rightarrow\sum_j e^{i(k-k^{\prime})ja}=N\delta_{k,k^{\prime}}'),
 s('将正变换代回逆变换','利用上式消去一个求和，并要求系数乘积为 1/N；对称选取各 1/√N。',r'u_j=N^{-1/2}\sum_k u_ke^{ikja},\quad u_k=N^{-1/2}\sum_j u_je^{-ikja},\quad\sum_j|u_j|^2=\sum_k|u_k|^2')],
 '实空间与动量空间维数必须同为 N；自旋与轨道简并需要另计。',kind='数学推导')
add(C,'integral','为什么态求和可以换成带有 L/(2π) 的积分','连续极限用于积分量，保留相同的边界与态计数。',[
 s('先算网格间距','周期长度 L 给 Δk=2π/L，相邻动量只占一个网格单元。',r'\Delta k=2\pi/L'),
 s('写成 Riemann 和','给求和乘上再除以 Δk，密网格时方括号内成为积分。',r'\sum_k f(k)=\frac1{\Delta k}\sum_k f(k)\Delta k\ \longrightarrow\ \frac L{2\pi}\int f(k)\,dk'),
 s('三维取三个独立间距的乘积','矩形周期盒体积 V=LxLyLz，每态的动量体积为 (2π)³/V。',r'\sum_{\mathbf k}\longrightarrow\frac V{(2\pi)^3}\int d^3k')],
 '系数有长度或体积单位，与 dk 或 d³k 抵消。有限系统的离散能级间距不能由积分式保留。')
bind(C,['eigen','complex','fourier','integral'],'eigen')

C='02-quantum'
add(C,'postulates','态、概率与时间因子：公设和推导的分界','以 Born 规则、厄米可观测量和 Schrödinger 方程为量子理论起点。',[
 s('写清理论起点','归一化态的模平方给测量概率；这是一条物理公设，不由矩阵代数单独推出。',r'P(a)=|\langle a|\psi\rangle|^2,\quad\langle\psi|\psi\rangle=1'),
 s('对能量本征分量解微分方程','H 不随时间变时令 ψ=Σcn(t)|n⟩；投影后每个分量满足一阶方程。',r'i\hbar\dot c_n=E_nc_n\Rightarrow c_n(t)=c_n(0)e^{-iE_nt/\hbar}'),
 s('重新相加并检查守恒','时间因子模为 1，故总概率守恒；不同能量之间的相对相位随时间变化并产生干涉。',r'|\psi(t)\rangle=\sum_nc_n(0)e^{-iE_nt/\hbar}|n\rangle')],
 'E×t/ℏ 无量纲；有时间依赖 H 时一般不能照用固定本征态展开的独立相位式。',kind='公设与推导')
add(C,'oscillator','自由粒子与谐振子的能级','取 p=−iℏ∂x、[x,p]=iℏ；势能在稳定极小值附近截断到二阶。',[
 s('自由粒子对平面波作用','将 eⁱᵏˣ 代入动能算符，二阶导数给 −k²。',r'-\frac{\hbar^2}{2m}\partial_x^2e^{ikx}=\frac{\hbar^2k^2}{2m}e^{ikx}'),
 s('定义无量纲升降算符','选系数使 a、a† 无量纲并满足 [a,a†]=1；展开乘积恢复动能与势能。',r'a=\sqrt{M\omega/(2\hbar)}x+\frac{ip}{\sqrt{2M\hbar\omega}},\quad H=\hbar\omega(a^\dagger a+1/2)'),
 s('用范数非负确定最低占据','a†a 的期望非负；不断下降必须在 a|0⟩=0 终止。反复作用 a† 使占据取 0、1、2…，得到等间隔能级。',r'E_n=\hbar\omega(n+1/2),\quad n=0,1,\ldots')],
 '零点能来自非对易性；令 ℏ→0 可恢复经典连续能量描述。',depends=['06-vibrations/mono'])
add(C,'mixing','二态反交叉与非简并微扰','只保留相关的两个态；v 可以是复数，哈密顿量须厄米。',[
 s('计算特征多项式','两对角能量为 E1、E2，非对角元的乘积为 |v|²。',r'(E_1-E)(E_2-E)-|v|^2=0'),
 s('完成平方解二次方程','分离平均能量与失谐，得到没有发散的精确两态解。',r'E_\pm=\frac{E_1+E_2}2\pm\sqrt{[(E_1-E_2)/2]^2+|v|^2}'),
 s('再取远离简并与正好简并两种极限','远离时展开平方根，恢复二阶修正；简并点上下各移 |v|，间隙 2|v|。',r'|v|\ll|E_1-E_2|:\quad\delta E_1\simeq\frac{|v|^2}{E_1-E_2};\qquad E_1=E_2:\Delta=2|v|')],
 '分母趋零说明非简并展开失效，不表示真实能量无穷大。')
add(C,'spin','自旋系数、费米交换与泡利限制','S=ℏσ/2 是自旋 1/2 表示；费米交换反对称性作为粒子统计的输入。',[
 s('由角动量代数选定矩阵系数','Pauli 矩阵满足 [σx,σy]=2iσz，因此乘 ℏ/2 才满足角动量对易关系。',r'[S_x,S_y]=i\hbar S_z,\quad S^2=3\hbar^2/4'),
 s('反对称化两粒子态','交换两个完整单粒子标签需变号；用两个乘积的差构造态。',r'\Psi_{ab}(1,2)=\frac{\phi_a(1)\phi_b(2)-\phi_b(1)\phi_a(2)}{\sqrt2}'),
 s('把 a 与 b 取成同一态','两个乘积完全相等，差为零，不能归一化。因此同一完整费米态禁止双占据。不同自旋是不同标签。',r'a=b\Rightarrow\Psi_{aa}=0')],
 'Pauli 矩阵 σ 与自旋 S 的交换系数不同；本课程的自旋模型会各自声明单位。',kind='表示与统计公设')
bind(C,['postulates','oscillator','mixing','spin'],'mixing')

C='03-statistics'
add(C,'canonical','Boltzmann 权重与热力学导数','系统弱接触大热库；固定 V 与粒子数，微态能量无显式温度依赖。',[
 s('对热库熵作一阶展开','总能量固定，系统占据 Es 时热库状态数与 exp[Sbath(Etot−Es)/kB] 成正比。热力学导数 ∂S/∂E=1/T 给出指数。',r'S_b(E_{\rm tot}-E_s)\simeq S_b(E_{\rm tot})-E_s/T'),
 s('归一化得到配分函数','把每态权重求和定义 Z，保证概率总和为 1。',r'P_s=e^{-\beta E_s}/Z,\quad Z=\sum_s e^{-\beta E_s},\quad\beta=1/(k_BT)'),
 s('对 β 和 T 求导','直接微分 Z 可将平均能量及方差写成导数；用 dβ/dT=−1/(kBT²) 得热容。',r'U=-\partial_\beta\ln Z,\quad C_V=\frac{\langle E^2\rangle-\langle E\rangle^2}{k_BT^2}'),
 s('自由能也能由概率直接恢复','把 lnPs=−βEs−lnZ 代入 Gibbs 熵，得到 S=kB(lnZ+βU)，再按定义 F=U−TS 消去 U。',r'S=-k_B\sum_sP_s\ln P_s=k_B\ln Z+U/T,\quad F=-k_BT\ln Z')],
 '能量方差非负，正则热容因而非负；若 H 本身依赖温度，求导还需处理这层有效参数依赖。',refs=['stat'])
add(C,'grand','化学势和巨正则权重','系统还可与热库交换粒子；化学势定义于给定热力学约束。',[
 s('热库熵再对粒子数展开','使用 dS=(dE−μdN)/T，粒子交换使概率指数多出 +βμN。',r'P_s\propto e^{-\beta(E_s-\mu N_s)},\quad\mathcal Z=\sum_se^{-\beta(E_s-\mu N_s)}'),
 s('从自由能变化解释 μ','固定 T、V 时增加粒子的可逆自由能代价给 μ；平均数由对 μ 求导恢复。',r'\mu=(\partial F/\partial N)_{T,V},\quad N=\beta^{-1}\partial_\mu\ln\mathcal Z'),
 s('数目可自由调节的平衡激发','声子总数不作为独立守恒约束，平衡时对该数目自由能驻定，得到 μph=0；电子数则通常需要单独固定。',r'(\partial F/\partial N_{\rm ph})_{T,V}=0\Rightarrow\mu_{\rm ph}=0')],
 'μ 不是任意给每种模式指定的能级，而是粒子数约束的乘子。',refs=['stat'])
add(C,'occupation','从单模式配分函数推 Fermi 和 Bose 分布','无相互作用或已知独立准粒子模式；令 x=exp[−β(ε−μ)]。',[
 s('费米模式只允许 n=0、1','配分函数是 1+x；按 n 加权的和仅剩 x。',r'\mathcal Z_F=1+x,\quad\langle n\rangle_F=\frac x{1+x}=\frac1{e^{\beta(\varepsilon-\mu)}+1}'),
 s('Bose 模式允许所有非负整数','几何级数收敛需 x<1；用 x∂x lnZ 得平均占据。',r'\mathcal Z_B=\sum_{n=0}^\infty x^n=\frac1{1-x},\quad\langle n\rangle_B=\frac x{1-x}'),
 s('检查经典与低温极限','ε−μ 远大于热能时，两种分布都趋于 Boltzmann 因子；费米低温是阶跃，声子取 μ=0。',r'\beta(\varepsilon-\mu)\gg1:\ f,n_B\simeq e^{-\beta(\varepsilon-\mu)}')],
 'Bose 平均数可以大于 1，它不是“至多一次出现”的事件概率。',refs=['stat'])
add(C,'thermal','从态密度积分到两能级热容','D(ε) 先定义为每个能级的 δ 函数计数；各模式能量与统计已知。',[
 s('用 δ 函数把求和重写为积分','每态计入一次，电子数与平均能量按 f 加权。',r'D(\varepsilon)=\sum_i\delta(\varepsilon-\varepsilon_i),\quad N=\int Df\,d\varepsilon,\quad U=\int\varepsilon Df\,d\varepsilon'),
 s('对 0、Δ 两态单独计算','Z=1+e⁻ᵝΔ；激发概率乘 Δ 给 U。',r'U=\frac{\Delta}{1+e^{\beta\Delta}}'),
 s('逐步对温度求导','先对 x=βΔ 求 dU/dx，再乘 dx/dT=−Δ/(kBT²)，两个负号抵消。',r'C_V=k_Bx^2\frac{e^x}{(1+e^x)^2},\qquad x=\Delta/(k_BT)')],
 'T→0 时激发冻结，T→∞ 时两态概率相同且 U 趋于 Δ/2，两个极限热容都趋零。')
bind(C,['canonical','grand','occupation','thermal'],'thermal')

