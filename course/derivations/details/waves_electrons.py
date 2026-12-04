from . import expand as d,line as l,guide as g

C='04-crystals'
g(C,'binding','先找平衡距离，再检查稳定性，最后解释弹簧常数。',[
 (r'A,B>0;\ p>q>0','排斥、吸引项的系数与幂指数，是示意模型的输入。'),
 (r'r_0,\ K','稳定平衡距离与该处势能曲率；K 的单位为能量/长度²。')])
d(C,'binding','平衡要求力为零',[
 l('对两个幂函数分别求导，先保留正负号。',r'V^\prime(r)=-pAr^{-p-1}+qBr^{-q-1}','力为零等价于此导数为零。'),
 l('把负项移到右边，再乘以 r 的正幂。',r'pAr_0^{-p-1}=qBr_0^{-q-1}\quad\Rightarrow\quad pA=qBr_0^{p-q}','这给平衡距离，但还没有证明它是极小值。'),
 l('二阶导数中用上一行消去 A，合并相同幂次。',r'V^{\prime\prime}(r_0)=p(p+1)Ar_0^{-p-2}-q(q+1)Br_0^{-q-2}','第一项变为 q(p+1)B 乘同一幂次；减去第二项后留下 p−q，因而为正。')])

C='05-reciprocal'
d(C,'interference','有限链求几何级数',[
 l('沿用第 01 章几何级数，只代入当前 z=eⁱqa。',r'S_N(q)=\frac{1-e^{iNqa}}{1-e^{iqa}}','先求振幅，再取模平方；不能先把每个散射点的强度相加。'),
 l('分子和分母各提取半角相位，公共因子 −2i 抵消。',r'S_N=e^{i(N-1)qa/2}\frac{\sin(Nqa/2)}{\sin(qa/2)}','前面的整体相位模为 1，故强度仅留下正弦比的平方。')])

C='06-vibrations'
g(C,'mono','从每条弹簧的势能逐步得到运动方程、色散和声速。',[
 (r'u_j','第 j 个原子相对平衡位置的位移，不是其绝对坐标。'),
 (r'M,K,a','原子质量、最近邻弹簧常数、相邻原子间距。'),
 (r'k,\omega','波矢与角频率；普通频率为 ω/(2π)。')])
d(C,'mono','对每根弹簧计一次势能',[
 l('只取包含 uj 的两条键；其余项对 uj 的导数为零。',r'V_{\text{含 }u_j}=\frac K2(u_j-u_{j-1})^2+\frac K2(u_{j+1}-u_j)^2','第一条是左键，第二条是右键；每条键在总势能中仍只计一次。'),
 l('对两个平方使用链式法则。右键的内层导数为 −1。',r'\frac{\partial V}{\partial u_j}=K(u_j-u_{j-1})-K(u_{j+1}-u_j)','再取负号得到力，就出现左右位移减去两倍中间位移的形式。')])
d(C,'mono','用平面波消去空间指标',[
 l('把时间与空间依赖都明确写进试探解。',r'u_j(t)=u\,e^{i(kja-\omega t)},\quad \ddot u_j=-\omega^2u_j','同一个模式中，所有格点有相同振幅模，只差相位。'),
 l('移动一个格点只给公共解乘一个相位。',r'u_{j+1}=e^{ika}u_j,\quad u_{j-1}=e^{-ika}u_j','将这三项代入运动方程，再约去非零公共振幅。'),
 l('先合并共轭指数，再使用半角恒等式。',r'e^{ika}+e^{-ika}-2=2(\cos ka-1)=-4\sin^2(ka/2)','时间二阶导与弹簧力各给一个负号，两边负号抵消，保证频率平方非负。')])
d(C,'mono','取稳定的正频率并展开',[
 l('频率平方开方时取非负频率，因此正弦外有绝对值。',r'\omega^2=\frac{4K}{M}\sin^2(ka/2)\quad\Rightarrow\quad\omega=2\sqrt{K/M}\,|\sin(ka/2)|','若漏掉绝对值，负 k 侧会错误地出现负的正频支。'),
 l('在 k=0 附近用 sinx≈x，读出 |k| 的系数。',r'\omega(k)\simeq 2\sqrt{K/M}\frac{|k|a}{2}=a\sqrt{K/M}\,|k|','这段线性色散的斜率就是长波声速；离开长波区后要对完整色散求导。')])
g(C,'diatomic','分别列两种质量的方程，再把行列式化成 ω² 的二次方程。',[
 (r'u_n,v_n','第 n 个晶胞内两种原子的位移。'),
 (r'a','整个两原子晶胞的长度；不同于单原子链一节的最近邻间距。'),
 (r'x=\omega^2','求根时的临时变量；最后还需取非负频率。')])
d(C,'diatomic','分别写两种原子的方程',[
 l('按实际连接关系列力：每个原子受到两根弹簧作用。',r'M_1\ddot u_n=K(v_n+v_{n-1}-2u_n),\quad M_2\ddot v_n=K(u_n+u_{n+1}-2v_n)','胞内键给无相位项，跨胞键给相邻晶胞的位移。'),
 l('代入同一个胞 Bloch 因子，再把未知振幅移到左边。',r'u_n=u e^{i(kna-\omega t)},\quad v_n=v e^{i(kna-\omega t)}','vn−1 带 e⁻ⁱka，un+1 带 eⁱka；这就确定了矩阵两非对角元的相位。')])
d(C,'diatomic','行列式为零得到二次方程',[
 l('先写两个对角元的乘积，减去两个非对角元的乘积。',r'(2K-M_1x)(2K-M_2x)-K^2(1+e^{-ika})(1+e^{ika})=0','这里 x=ω²；求零行列式是为了使位移向量有非零解。'),
 l('展开并使用相位乘积的半角形式。',r'(1+e^{-ika})(1+e^{ika})=2+2\cos ka=4\cos^2(ka/2)','常数项变为 4K²[1−cos²(ka/2)]，故二次方程只含 sin²。')])

C='07-phonons'
g(C,'debye','把“数模式—求热能—求热容—取低温极限”四个环节接起来。',[
 (r'N,\ D(\omega)','原子数与整个样品的频率态密度；D dω 给该频段的模式数。'),
 (r'c,\omega_D,\Theta_D','有效声速、Debye 截止角频率、对应温度 ℏωD/kB。'),
 (r'x=\hbar\omega/(k_BT)','积分换元使用的无量纲频率。')])
d(C,'debye','由波矢球壳求频率态密度',[
 l('球壳体积是 4πk²dk，乘态计数因子与三种极化。',r'D(\omega)d\omega=3\frac V{(2\pi)^3}4\pi k^2dk','三极化已经乘在这里，后面不能再额外乘 3。'),
 l('在线性色散中，k=ω/c、dk=dω/c。',r'D(\omega)=\frac{3V}{2\pi^2c^3}\omega^2\equiv A\omega^2','先把所有与频率无关的因子记为 A，便于用总模式数归一。'),
 l('积分到截止频率，要求总共恰好有 3N 个模式。',r'3N=\int_0^{\omega_D}A\omega^2d\omega=\frac{A\omega_D^3}{3}\quad\Rightarrow\quad A=\frac{9N}{\omega_D^3}','因而系数 9N 来自积分中的 1/3，不是增加了新的极化。')])
d(C,'debye','对热能在固定频率下求导',[
 l('先求一个固定频率模式的热容。x 随温度变化，而 ω 保持不变。',r'\frac{\partial n_B}{\partial T}=\frac{x}{T}\frac{e^x}{(e^x-1)^2},\quad C_\omega=k_Bx^2\frac{e^x}{(e^x-1)^2}','该模式的零点能不依赖温度，所以没有出现在热容中。'),
 l('将已经归一的 DOS 乘单模热容，再换积分变量。',r'\omega=\frac{k_BT}{\hbar}x,\quad d\omega=\frac{k_BT}{\hbar}dx,\quad \omega^2d\omega=\left(\frac{k_BT}{\hbar}\right)^3x^2dx','DOS 给 x²，单模热容再给 x²，合在一起就是 x⁴。'),
 l('将积分上限也换元，并把温度系数写成 T/ΘD。',r'x_{\max}=\frac{\hbar\omega_D}{k_BT}=\frac{\Theta_D}{T},\quad\frac{(k_BT/\hbar)^3}{\omega_D^3}=\left(\frac{T}{\Theta_D}\right)^3','本计算先在固定频率下求导，再换元；不会漏掉随温度移动的积分上限。')])
d(C,'debye','低温把上限延至无穷',[
 l('低温使上限很大，尾部含指数衰减因子；先用几何级数的导数展开。',r'\frac{e^x}{(e^x-1)^2}=\frac{e^{-x}}{(1-e^{-x})^2}=\sum_{n=1}^\infty n e^{-nx}','对 x>0 的正项求和可与积分交换。'),
 l('每一项令 y=nx，四次幂和积分测度分别贡献 n 的负幂。',r'\int_0^\infty x^4e^{-nx}dx=n^{-5}\int_0^\infty y^4e^{-y}dy=\frac{4!}{n^5}','最后一个积分可连续分部积分四次；再乘求和中的 n，留下 n⁻⁴。')])

C='08-fermi-gas'
g(C,'count','先数费米球内的态，再求累计态数对能量的导数。',[
 (r'n=N/V','电子数密度；每个 k 的两种自旋已计入 N。'),
 (r'D(\varepsilon)','整个样品的能量态密度；除以 V 才是每体积值。'),
 (r'E_F,\ T_F','零温费米能与 EF/kB 定义的简并温度。')])
d(C,'count','对累计态数求能量导数',[
 l('将费米球计数中的 kF 换成给定能量 ε 对应的半径。',r'N(<\varepsilon)=\frac V{3\pi^2}k(\varepsilon)^3=\frac V{3\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2}\varepsilon^{3/2}','自旋因子已经在球计数的系数中。'),
 l('按定义对累计数求导，幂次 3/2 降为 1/2。',r'D(\varepsilon)=\frac{dN(<\varepsilon)}{d\varepsilon}=\frac V{3\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2}\frac32\sqrt{\varepsilon}','3 与导数的分子抵消，给出最终的 1/(2π²)。')])
g(C,'sommerfeld','区分固定粒子数与固定化学势，亲自看见热容中 D′ 项的抵消。',[
 (r'f,\ \phi(\varepsilon)','Fermi 分布与待积分的光滑权重；求 N 时 φ=D，求 U 时 φ=εD。'),
 (r'\delta\mu=\mu(T)-E_F','为保持 N 不变而产生的化学势位移，量级为 T²。'),
 (r'A_T=\pi^2(k_BT)^2/6','本段临时简写，避免反复抄写同一温度系数。')])
d(C,'sommerfeld','把 Fermi 阶跃的展宽单独拿出',[
 l('定义权重的原函数并分部积分，边界项在 ε=0 和无穷远消失。',r'F(\varepsilon)=\int_0^\varepsilon\phi(s)ds,\quad I=\int_0^\infty\phi f\,d\varepsilon=\int_0^\infty F(-\partial_\varepsilon f)d\varepsilon','热窗导数集中在 μ 附近，比直接展开整个分布容易。'),
 l('换成以 μ 为中心的无量纲变量，得到一个偶对称的权重。',r'x=\frac{\varepsilon-\mu}{k_BT},\quad w(x)=\frac{e^x}{(1+e^x)^2}=w(-x)','当 μ≫kBT 时，下限可延到负无穷；误差为指数小。'),
 l('展开 F，再用权重的零阶、一阶、二阶矩积分。',r'F(\mu+k_BTx)=F(\mu)+k_BTx\,\phi(\mu)+\tfrac12(k_BTx)^2\phi^\prime(\mu)+\cdots','∫w=1、∫xw=0、∫x²w=π²/3；奇项消失，二阶矩乘 Taylor 系数 1/2 就给 π²/6。')],
 '这里使用的热窗二阶矩是已明确列出的标准积分，课程的独立数值积分会核对它；展开还要求 φ 在热窗内光滑。')
d(C,'sommerfeld','先让粒子数保持不变',[
 l('把 φ 换为 D，用 AT 简写温度系数。',r'N(T)=\int_0^\mu D(\varepsilon)d\varepsilon+A_TD^\prime(\mu)+O(T^4)','这一行允许 μ 随温度变化。'),
 l('令 μ=EF+δμ，将上限位移积分展开到首阶，再减去零温粒子数。',r'0=N(T)-N(0)=D(E_F)\delta\mu+A_TD^\prime(E_F)+O(T^4)','δμ 本身是 T² 量级；因此 AT 中用 μ 还是 EF 的差别只到 T⁴ 才出现。')])
d(C,'sommerfeld','再计算内能并求温度导数',[
 l('现在换 φ=εD。对 εD 求导时两项都要保留。',r'U(T)-U(0)=E_FD(E_F)\delta\mu+A_T[D(E_F)+E_FD^\prime(E_F)]+O(T^4)','第一项来自积分上限移动，后两项来自热窗展宽。'),
 l('代入上一小步求出的 δμ，明确写出抵消项。',r'U(T)-U(0)=-A_TE_FD^\prime(E_F)+A_TD(E_F)+A_TE_FD^\prime(E_F)+O(T^4)','只剩 AT D(EF)。再对 T 求导，T² 带出系数 2，得到线性热容。')])

C='10-tight-binding'
g(C,'projection','把跃迁算符真正作用到 Fourier 态，看清余弦从哪里出现。',[
 (r'|j\rangle,\ |k\rangle','正交局域轨道与它们的归一 Fourier 叠加。'),
 (r'\varepsilon_0,\ -t','同胞在位能与最近邻矩阵元；负号属于当前约定。')])
d(C,'projection','代入归一 Fourier 态',[
 l('先让一边的跃迁作用；内积把求和中的位置挑出来。',r'\sum_j|j\rangle\langle j+1|k\rangle=\frac1{\sqrt N}\sum_j e^{ik(j+1)a}|j\rangle=e^{ika}|k\rangle','向另一边的跃迁同理给 e⁻ⁱka。'),
 l('把两种方向与在位能重新相加，公共态因子仍是 |k⟩。',r'H|k\rangle=[\varepsilon_0-t e^{ika}-t e^{-ika}]|k\rangle','由本征方程，方括号就是能量；指数的和等于 2coska。')])

C='11-semiconductors'
g(C,'carriers','完整保留积分测度中的 2π，得到有效态密度和本征浓度。',[
 (r'E_C,E_V;\ m_c,m_v','导带底、价带顶与两个正的带边有效质量。'),
 (r'g_c,g_v','包括自旋与等价谷的简并度；不能在积分后重复乘。'),
 (r'N_C,N_V','有效态密度，单位是体积的倒数；它们本身随温度变化。')])
d(C,'carriers','对 Gaussian 动量分布积分',[
 l('把与动量无关的带边能量提出积分，定义一个正系数 α。',r'n=g_c e^{-\beta(E_C-\mu)}\prod_{\nu=x,y,z}\int\frac{dq_\nu}{2\pi}e^{-\alpha q_\nu^2},\quad\alpha=\frac{\hbar^2}{2m_ck_BT}','抛物带的三个方向可独立积分。'),
 l('每个方向用 Gaussian 积分，并保留测度的分母。',r'\int\frac{dq}{2\pi}e^{-\alpha q^2}=\frac{\sqrt{\pi/\alpha}}{2\pi}=\sqrt{\frac{m_ck_BT}{2\pi\hbar^2}}','三个方向相乘给 3/2 次幂；再乘 gc，即为 NC。')])

C='12-transport'
g(C,'drude','按“受力—速度—电流”的顺序计算，分别核对直流与交流。',[
 (r'e>0,\ -e','e 是电荷量大小，电子实际带 −e。'),
 (r'\tau,\ m,\ n','平均速度的弛豫时间、抛物带质量与电子数密度。'),
 (r'e^{-i\omega t}','本教程采用的交流时间约定，决定分母中虚部的符号。')])
d(C,'drude','平衡外力与速度衰减',[
 l('在直流稳态令加速度为零，将衰减项移到另一边。',r'0=-e\mathbf E-\frac m\tau\mathbf v\quad\Rightarrow\quad\mathbf v=-\frac{e\tau}{m}\mathbf E','电子速度逆着电场；碰撞越频繁，τ 越小，漂移越慢。'),
 l('电流密度等于每个粒子的电荷乘粒子数流。',r'\mathbf j=n(-e)\mathbf v=n(-e)\left(-\frac{e\tau}{m}\mathbf E\right)','两个负号使电流沿电场，电场前的系数按定义就是电导。')])
d(C,'drude','让时间导数变成 −iω',[
 l('对 E、v 都使用同一个复振幅时间因子，再约去它。',r'-i\omega m\mathbf v_\omega=-e\mathbf E_\omega-\frac m\tau\mathbf v_\omega','只有在时间约定一致时，实部响应和虚部相位才可比较。'),
 l('将速度项合并，提出 m/τ。',r'\frac m\tau(1-i\omega\tau)\mathbf v_\omega=-e\mathbf E_\omega','解出速度并乘 −ne，便得到交流电导；ω→0 必须回到直流结果。')])
