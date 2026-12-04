from . import expand as d,line as l,guide as g

C='01-math'
g(C,'eigen','从本征方程出发，算清两格点的能量与归一化本征向量。',[
 (r'\varepsilon_0','每个格点相同的在位能；它整体平移能谱。'),
 (r't','实跃迁参数，本例矩阵的非对角元是 −t。'),
 (r'v=(a,b)^T','两个分量是两个格点的振幅，归一化要求模平方和为 1。')])
d(C,'eigen','厄米性约束本征值与内积',[
 l('先把本征方程左乘本征向量的共轭转置。',r'v^\dagger Av=\lambda\,v^\dagger v','厄米矩阵的这个期望值为实数，非零向量的范数平方为正。'),
 l('再对两个本征态分别让 A 向右、向左作用。',r'\langle v_m|A|v_n\rangle=\lambda_n\langle v_m|v_n\rangle=\lambda_m\langle v_m|v_n\rangle','两种算法给同一个矩阵元，移项便得到不同本征值的正交性。')])
d(C,'eigen','对两格点实际计算',[
 l('先把矩阵与待求向量写出来，避免只记最后的能量。',r'H=\begin{pmatrix}\varepsilon_0&-t\\-t&\varepsilon_0\end{pmatrix},\quad v=\binom ab','本节选择非对角元为 −t；若把符号换掉，低能态的相对符号也会变。'),
 l('按二阶行列式的定义展开：对角乘积减去非对角乘积。',r'\det(H-EI)=(\varepsilon_0-E)^2-(-t)(-t)=0','平方等于 t²，因此有两个根。'),
 l('对低根代回第一行，求分量比；最后才归一化。',r'E=\varepsilon_0-t:\quad t(a-b)=0,\quad a=b,\quad |a|^2+|b|^2=2|a|^2=1','取整体相位使 a 为正，得到对称态。高根同样代入给 a=−b。')],
 't=0 时两态简并，任何正交归一组合都可作为本征基；此时不能用除以 t 的步骤固定分量比。')
g(C,'fourier','弄清允许波矢、1/√N 和求和后的 Kronecker 符号各自来自哪里。',[
 (r'N,\ a','格点总数与间距；周期总长为 Na。'),
 (r'j,\ m','位置指标与波矢编号，均取 N 个互异值。'),
 (r'\delta_{kk^\prime}','两个离散波矢相同为 1，不同为 0；它不是 Dirac δ 函数。')])
d(C,'fourier','求有限几何级数',[
 l('把和记成 S，用 zS 错开一项再相减。',r'S=1+z+\cdots+z^{N-1},\quad S-zS=1-z^N','当 z≠1 时才可以除以 1−z。'),
 l('把允许波矢的差放入 z，区分相同和不同波矢。',r'z=e^{2\pi i(m-m^\prime)/N},\quad z^N=1','不同编号模 N 不同，则 z≠1、和为零；相同编号时每项都是 1，和为 N。')])
d(C,'fourier','将正变换代回逆变换',[
 l('先保留未知的变换系数 A、B，把两次变换连在一起。',r'u_j=AB\sum_{\ell}u_\ell\sum_k e^{ik(j-\ell)a}=ABN\,u_j','正交关系消去了求和。要还原原向量，必须 AB=1/N。'),
 l('选对称归一化，再用同一正交关系计算总模平方。',r'\sum_j|u_j|^2=\frac1N\sum_{kk^\prime}u_k u_{k^\prime}^*\sum_j e^{i(k-k^\prime)ja}','内层和给 Nδ，留下每个波矢振幅的模平方，说明变换不改变范数。')])

C='02-quantum'
g(C,'oscillator','理解升降算符如何把微分方程变成代数，以及零点能中的 1/2。',[
 (r'M,\omega','振子质量与正角频率；本单元的自由粒子质量写作 m。'),
 (r'a,\ a^\dagger','无量纲的下降、上升算符；这里的 a 不是格距。'),
 (r'\hat n=a^\dagger a','数算符；其本征值 n 是非负整数。')])
d(C,'oscillator','定义无量纲升降算符',[
 l('把两个实系数单独记为 α、β，方便检查展开中的交叉项。',r'\alpha=\sqrt{\frac{M\omega}{2\hbar}},\quad\beta=\frac1{\sqrt{2M\hbar\omega}},\quad a=\alpha x+i\beta p','x、p 都厄米，所以取共轭只把 i 改成 −i。'),
 l('使用给定的 [x,p]=iℏ，先验证归一系数。',r'[a,a^\dagger]=-2i\alpha\beta[x,p]=2\alpha\beta\hbar=1','这一步决定了后面每次升降的能量间隔。'),
 l('展开 a†a；交叉项不能像普通数那样直接抵消。',r'a^\dagger a=\alpha^2x^2+\beta^2p^2+i\alpha\beta[x,p]=\frac{M\omega x^2}{2\hbar}+\frac{p^2}{2M\hbar\omega}-\frac12','移走 −1/2，再乘 ℏω，恰好恢复振子的势能和动能。')])
d(C,'oscillator','用范数非负确定最低占据',[
 l('先用范数证明数算符不可能有负本征值。',r'\langle n|a^\dagger a|n\rangle=\|a|n\rangle\|^2=n\geq0','这里假设本征态已归一化。'),
 l('对易关系说明 a 会把本征值减 1，a† 会把它加 1。',r'[\hat n,a]=-a,\quad[\hat n,a^\dagger]=a^\dagger','如果下降过程永不终止，就会出现负范数平方。因此最低态必须被 a 湮灭，其本征值为零。')])
g(C,'mixing','先精确解二态问题，再从精确结果取弱混合极限。',[
 (r'E_1,E_2','两个未耦合态的能量。'),
 (r'v','复耦合矩阵元；另一非对角元为 v*。'),
 (r'\bar E,\delta','平均能量与半失谐，仅是简化计算的记号。')])
d(C,'mixing','完成平方解二次方程',[
 l('定义平均能量与半失谐，原两能量可无损地改写。',r'\bar E=(E_1+E_2)/2,\quad\delta=(E_1-E_2)/2,\quad E_{1,2}=\bar E\pm\delta','这只是代数换元，不是一项近似。'),
 l('把换元代入上一行的特征方程，用平方差恒等式。',r'(\bar E+\delta-E)(\bar E-\delta-E)-|v|^2=(E-\bar E)^2-\delta^2-|v|^2=0','先把能量原点移到平均值，再开平方，就不会漏掉两支解。')])
d(C,'mixing','再取远离简并与正好简并两种极限',[
 l('令 Δ=E₁−E₂≠0，选趋于 E₁ 的那条根，先提出 |Δ|。',r'E_{\to E_1}=\bar E+\frac{\Delta}{2}\sqrt{1+\frac{4|v|^2}{\Delta^2}}','这一写法在 Δ 正负两侧都选中了正确分支。'),
 l('用 √(1+x)=1+x/2+O(x²)，保留耦合的二次项。',r'E_{\to E_1}=E_1+\frac{|v|^2}{E_1-E_2}+O(|v|^4/|\Delta|^3)','小参数是 |v/Δ|；当 Δ 趋零时，该展开不再可用，但精确根仍有限。')])

C='03-statistics'
g(C,'canonical','从归一权重逐次求导，得到平均能量、能量涨落和热容。',[
 (r'\beta=1/(k_BT)','逆温度，单位为能量的倒数。'),
 (r'Z,\ P_s','配分函数与微态 s 的概率。'),
 (r'\langle E\rangle,\ \operatorname{Var}E','平均能量与方差；求导时能级本身不随温度改变。')])
d(C,'canonical','对 β 和 T 求导',[
 l('先对配分函数求导；每个指数带出 −Es。',r'\partial_\beta Z=-\sum_s E_s e^{-\beta E_s},\quad\frac{\partial_\beta Z}{Z}=-\langle E\rangle','除以 Z 就把未归一权重变成概率，因而识别出平均能量。'),
 l('平均能量也是分式；对分子和分母都要求导。',r'\partial_\beta\langle E\rangle=-\langle E^2\rangle+\langle E\rangle^2=-\operatorname{Var}E','分母的导数给正的平均值平方；漏掉它就不会得到方差。'),
 l('最后用链式法则，把 β 导数换成温度导数。',r'\frac{d\beta}{dT}=-\frac1{k_BT^2},\quad C_V=\frac{\partial\langle E\rangle}{\partial\beta}\frac{d\beta}{dT}','两个负号抵消，热容非负也由此变得直观。')])
g(C,'occupation','看清粒子统计如何改变单模式允许的占据数，以及平均数怎样算。',[
 (r'x=e^{-\beta(\varepsilon-\mu)}','一个粒子的未归一权重，不是位置坐标。'),
 (r'n','该单粒子模式的占据数；不是本章其他地方的粒子密度。'),
 (r'\mathcal Z_F,\mathcal Z_B','单模式的费米、玻色巨配分函数。')])
d(C,'occupation','Bose 模式允许所有非负整数',[
 l('先对所有可能占据数求和；收敛条件是 x<1。',r'\mathcal Z_B=1+x+x^2+\cdots=(1-x)^{-1}','独立 Bose 模式的权重随占据数按几何级数增加。'),
 l('给每项乘上 n，恰好等于 x 乘对 x 的导数。',r'\sum_{n=0}^\infty n x^n=x\frac{d}{dx}\frac1{1-x}=\frac{x}{(1-x)^2}','再除以配分函数，就把加权和变成平均占据数。')])
g(C,'thermal','把两态平均能量对温度的求导拆成两次简单求导。',[
 (r'\Delta>0','激发态相对基态的能量差。'),
 (r'x=\Delta/(k_BT)','无量纲能隙；升温意味着 x 减小。')])
d(C,'thermal','逐步对温度求导',[
 l('先只对无量纲变量 x 求导，把 Δ 当常数。',r'U=\frac{\Delta}{1+e^x},\quad\frac{dU}{dx}=-\frac{\Delta e^x}{(1+e^x)^2}','x 增大会降低激发概率，因此导数为负。'),
 l('再计算 x 对温度的变化，按链式法则相乘。',r'\frac{dx}{dT}=-\frac{\Delta}{k_BT^2},\quad C_V=\frac{\Delta^2}{k_BT^2}\frac{e^x}{(1+e^x)^2}','利用 Δ²/(kBT²)=kB x²，便得到正文中的无量纲形式。')])
