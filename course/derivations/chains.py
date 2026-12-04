from . import add,bind,step as s

C='25-ising-transfer'
add(C,'transfer','由 Boltzmann 和到转移矩阵本征值','经典 s=±1，J>0，L 点周期环；h 具有能量单位。',[
 s('每个场能向左右各分一半','逐键乘积时每个自旋出现两次半场，恢复且只恢复一次原来的场项。',r'e^{-\beta H}=\prod_jT_{s_js_{j+1}},\quad T_{ss^{\prime}}=e^{\beta[Jss^{\prime}+h(s+s^{\prime})/2]}'),
 s('相邻指标求和就是矩阵乘法','闭环 sL+1=s1 对首尾指标再求和即取迹，故无需枚举整个环。',r'Z_L=\operatorname{Tr}T^L=\lambda_+^L+\lambda_-^L'),
 s('用迹与行列式解二阶特征方程','trT=2eᵝᴶcoshβh，detT=e²ᵝᴶ−e⁻²ᵝᴶ。代入求根公式得到本征值；无限长时最大正本征值主导。',r'\lambda_\pm=e^{\beta J}\cosh\beta h\pm\sqrt{e^{2\beta J}\sinh^2\beta h+e^{-2\beta J}},\quad f=-k_BT\ln\lambda_+')],
 'T>0 时所有矩阵元严格正，最大本征值单一且平滑；此处根号内严格正也可直接验证，故自由能没有有限温奇点。')
add(C,'thermo','能量、热容与零自发磁化','先取热力学极限，再考虑 h→0；β=1/(kBT)。',[
 s('零场本征值化为双曲函数','对称和反对称向量分别给两根，λ+=2coshβJ。用 u=−∂βlnλ+ 求每点能量。',r'u=-J\tanh(\beta J)'),
 s('对温度应用链式法则','dβ/dT=−1/(kBT²)，d tanhx/dx=sech²x，两负号抵消。',r'\frac{C}{Lk_B}=(\beta J)^2\operatorname{sech}^2(\beta J)'),
 s('对场求导而非直接猜磁化','m=(1/β)∂hlnλ+，化简后 h→0 为零，只要 β 有限；T=0 的极限顺序另论。',r'm=\frac{\sinh\beta h}{\sqrt{\sinh^2\beta h+e^{-4\beta J}}}\xrightarrow[h\to0]{T>0}0')],
 'βJ=1 得 u/J≈−0.761594、C/(LkB)≈0.419974。有限温热容峰并不伴随自由能奇点。')
add(C,'correlation','自旋插入如何给出关联长度','h=0，S=diag(1,−1)，q=λ−/λ+=tanhβJ；距离以格点计。',[
 s('把两个自旋写成矩阵插入','加权和中插入 s0、sr 等价于在环上两处插 S。',r'\langle s_0s_r\rangle_L=\frac{\operatorname{Tr}(S T^r S T^{L-r})}{\operatorname{Tr}T^L}'),
 s('到 T 的本征基计算迹','S 把对称态与反对称态互换，故分子为 λ+ᴸ⁻ʳλ−ʳ+λ−ᴸ⁻ʳλ+ʳ；约去 λ+ᴸ。',r'\langle s_0s_r\rangle_L=\frac{q^r+q^{L-r}}{1+q^L}\xrightarrow[L\to\infty]{}q^r'),
 s('和指数衰减逐项比较','qʳ=eʳˡⁿq，读出 ξ=−1/lnq。低温 tanhβJ≈1−2e⁻²ᵝᴶ，再用 ln(1−x)≈−x。',r'\xi=-\frac1{\ln\tanh\beta J}\simeq\tfrac12e^{2\beta J}')],
 '任意 T>0 的 q<1，因此远距关联为零；T→0 时 ξ 发散。有限环的第二条路径在 r 接近 L 或 ξ≈L 时不可略去。')
bind(C,['transfer','transfer','thermo','correlation','transfer'],['thermo','correlation'])

C='26-transverse-ising'
add(C,'jw','Jordan—Wigner 字符串如何消除自旋的统计冲突','先旋转 τz=σx、τx=σz，τy=−σy；n=(1−τz)/2，τ+=(τx+iτy)/2。',[
 s('用局域升降算符定义费米算符','取 cj=(Πℓ<jτℓz)τj+，则 c†c=τ−τ+=(1−τz)/2。字符串在同一点平方为 1。',r'c_j=P_{<j}\tau_j^+,\quad\tau_j^z=1-2n_j,\quad P_{<j}=\prod_{\ell<j}(1-2n_\ell)'),
 s('不同格点交叉时恰多一个负号','i<j 时 cj 的字符串跨过 i 点，τiz 与 τi± 反对易；其余点都对易，因此 {ci,cj}=0、{ci,cj†}=0。相邻键的长字符串互相消掉。',r'\tau_j^x\tau_{j+1}^x=(c_j^\dagger-c_j)(c_{j+1}^\dagger+c_{j+1})'),
 s('完整保留常数、配对与环尾符号','横场项为 −hL+2hΣn，键包含跃迁及配对。跨过环尾时剩总宇称 P=(−1)N，给 cL+1=−P c1。',r'H=-J\sum_j(c_j^\dagger-c_j)(c_{j+1}^\dagger+c_{j+1})+2h\sum_jn_j-hL,\quad c_{L+1}=-P c_1')],
 '偶宇称 P=+1 对应反周期 k=(2m+1)π/L；奇宇称对应周期 k。映射精确，但自旋关联中仍可能保留长字符串。',refs=['tfim'])
add(C,'spectrum','二次费米矩阵、临界点与有限链能级','J>0、g=h/J≥0，格距设 1；固定 JW 边界与宇称后 Fourier。',[
 s('分别变换在位、跃迁和配对','正常项 ξk=2J(g−cosk)，奇配对项可选为 2J sink；Nambu 相位选择只改变 Pauli 矩阵的表面形式。',r'\mathcal H(k)=2J[(g-\cos k)\tau_z+\sin k\,\tau_y]'),
 s('利用 Pauli 反对易求平方','τzτy+τyτz=0，矩阵平方为标量，故正激发能是两系数平方和的根。最小点 k=0。',r'\epsilon_k=2J\sqrt{1+g^2-2g\cos k},\quad\Delta_{\rm bulk}=2J|1-g|'),
 s('临界展开并重建基态能','g=1、小 k 时 ε≈2J|k|。二次 Hamiltonian 对角后每正模给 −ε/2 真空贡献，但必须满足所选物理宇称。',r'H=\sum_k\epsilon_k(\gamma_k^\dagger\gamma_k-\tfrac12),\quad E_{0,\rm even}=-\tfrac12\sum_{k\in\rm AP}\epsilon_k')],
 'h=0 的周期 L≥3 铁磁能量 −JL，J=0 时 −hL；有序侧不同宇称真空的能差可指数小，不等于体激发代价。')
add(C,'order','磁化的 1/8 指数和有限链的零均值','无限链、T=0，先取 L→∞ 再以无穷小纵场选方向；g∈[0,1)。',[
 s('用对称性解释有限链零平均','全体自旋翻转算符 P 与 H 对易而将 σz 变号；非简并宇称本征态的期望因而等于其负值。',r'P\sigma_j^zP^{-1}=-\sigma_j^z\Rightarrow\langle\sigma_j^z\rangle=0'),
 s('用长距关联定义平方序参量','σz 自旋关联映射为含字符串的费米偶数乘积；Gaussian 真空的 Wick 收缩化为 Toeplitz 行列式，不能只用一个费米二点函数代替。',r'm_z^2=\lim_{r\to\infty}\langle\sigma_0^z\sigma_r^z\rangle'),
 s('调用行列式渐近再计算系数','有序侧相关符号的 log Fourier 系数为 cn=gⁿ/(2n)、c−n=−gⁿ/(2n)，c0=0（移位符号按关联定义选取）。强 Szegő 定理给 exp(Σn n cn c−n)，几何对数和给 (1−g²)¹⁄⁴。',r'm_z^2=\exp\left[-\frac14\sum_{n\ge1}\frac{g^{2n}}n\right]=(1-g^2)^{1/4},\quad m_z=(1-g^2)^{1/8}')],
 'Wick 行列式表示和强 Szegő 渐近是本单元明确调用的输入，其条件与计算过程见第 33 章及作者讲义；g=1 时符号奇异，不能直接套平滑版本。无序侧远距关联为零。',kind='精确解与定理应用',refs=['tfim','toeplitz'],depends=['33-ising-monte-carlo/magnetization'])
bind(C,['spectrum','jw','spectrum','order','spectrum'],'spectrum')

C='27-spin-chains'
add(C,'twospins','自旋守恒与两格点的全部系数','S=σ/2，ℏ=1，J>0，Heisenberg 的正号取反铁磁。',[
 s('用升降算符拆横向交换','同一项升一个降一个，所以 XXZ 保持总 Sz；XY 的 S+S+ 和 S−S− 项则改变总 Sz 两单位。',r'S_i^xS_j^x+S_i^yS_j^y=\tfrac12(S_i^+S_j^-+S_i^-S_j^+),\quad[H_{\rm XXZ},\sum_jS_j^z]=0'),
 s('由总自旋平方求 Heisenberg 谱','展开 (S₁+S₂)²，Sᵢ²=3/4，总 S=0 或 1。',r'\mathbf S_1\cdot\mathbf S_2=\tfrac12[S_{\rm tot}(S_{\rm tot}+1)-3/2],\quad E_s=-3J/4,\ E_t=J/4'),
 s('产品态少了横向相干降低','在 ↑↓、↓↑ 子空间矩阵对角为 −J/4，非对角为 J/2；反对称叠加能量再降 J/2。',r'H_{S^z=0}=J\begin{pmatrix}-1/4&1/2\\1/2&-1/4\end{pmatrix},\quad\langle\uparrow\downarrow|H|\uparrow\downarrow\rangle=-J/4')],
 '一条键的能隙为 J。周期两点链若将左右键都计入，会成为两条重复键，验收单键谱时应使用开链。')
add(C,'free','XX 与 XY 的自由费米解','开链或正确宇称边界，选择 n=Sz+1/2；零场 XX 为半填充。',[
 s('最近邻字符串相消，XX 只剩跃迁','升降项的 J/2 成为跃迁系数，Sz=n−1/2 给化学势 −h。纵向 Δ 项却是四费米密度作用。',r'\xi_k=J\cos k-h,\quad H_\Delta=J\Delta\sum_j(n_j-\tfrac12)(n_{j+1}-\tfrac12)'),
 s('填满负能态求 XX 能量密度','h=0 时 cosk<0 的半个 BZ 被填，积分不用额外自旋二重简并。',r'e_0=\frac1{2\pi}\int_{\pi/2}^{3\pi/2}J\cos k\,dk=-J/\pi'),
 s('XY 各向异性只需新增配对系数','用 SxSx−SySy=(S+S++S−S−)/2，得到 Jγ/2 的相邻配对。其 Fourier 系数的奇部分为 (Jγ/2)(eⁱᵏ−e⁻ⁱᵏ)=iJγ sink；和 ξk 一起代入已证二态谱，不重新对角化。',r'\epsilon_k=\sqrt{(J\cos k-h)^2+(J\gamma\sin k)^2}')],
 'γ=0、|h|<J 有费米点；γ≠0 时一般开隙，|h|=J 仍可闭隙。Δ≠0 的 XXZ 不能使用该二次矩阵代替相互作用。')
add(C,'bethe','XXZ 相图中哪些来自可算的精确解','无限、零温、零场、反铁磁 J>0；先参数化 Δ=cosγ、0<γ<π。',[
 s('Bethe 叠加用接触条件决定散射','在各粒子次序固定的区域叠加平面波；相邻翻转处的 Schrödinger 方程给交换振幅比，周期绕环令一次传播相位等于所有二体散射相位乘积。',r'\psi(x_1,\ldots,x_M)=\sum_{P}A(P)e^{i\sum_jk_{Pj}x_j},\quad e^{ik_jL}=\prod_{\ell\ne j}S(k_j,k_\ell)'),
 s('热力学根密度满足线性积分方程','对 Bethe 方程取对数、对快度 λ 求导，再把相邻根间距转成密度。一个常用快度约定给 ρ+a₂*ρ=a₁，an=sin(nγ)/[2π(coshλ−cosnγ)]。Fourier 后卷积变乘积。',r'\widehat\rho(\omega)=\frac{\widehat a_1}{1+\widehat a_2}=\frac1{2\cosh\gamma\omega},\quad\rho(\lambda)=\frac1{4\gamma}\operatorname{sech}\frac{\pi\lambda}{2\gamma}'),
 s('用 dressed 激发检查是否有隙','同一核求解能量的线性方程，得到 spinon 能量 ∝sech[πλ/(2γ)]，在 |λ|→∞ 连续趋零。因此 −1<Δ<1 无隙；γ→0 的 Heisenberg 极限也无隙，带边际对数修正。',r'\epsilon_{\rm sp}(\lambda)=\frac{\pi J\sin\gamma}{2\gamma}\operatorname{sech}\frac{\pi\lambda}{2\gamma}'),
 s('两侧相区需要不同论证','Δ<−1 时单键同向能量 JΔ/4 比反向块 −JΔ/4±J/2 都低，全同向态同时使每键最低，故为全局基态。Δ>1 的 Néel 有隙相来自 Δ=coshη 的 Bethe 解；不能用上面实 γ 的公式越界代入。',r'E_{\parallel}=J\Delta/4,\quad E_{\rm anti,\pm}=-J\Delta/4\pm J/2')],
 '根密度核、散射完备性与 Δ>1 解是 Bethe 方法的输入，推导细节和允许根结构见作者讲义。有限 Sz=0 扇区不覆盖铁磁基态；Δ=−1 为边界点，应单列。',kind='精确解的展开与适用范围',refs=['spinchain'])
add(C,'sector','组合数、交换矩阵元与磁场能移','L 个 S=1/2，自旋上数 nup 固定；XXZ 保持该扇区。',[
 s('从 L 个位置选择 nup 个上自旋','每一种选择对应一个二进制基态，因此维数为组合数。',r'\dim\mathcal H_{n_\uparrow}=\binom L{n_\uparrow},\quad S^z_{\rm tot}=n_\uparrow-L/2'),
 s('对相反邻居计算升降作用','S+|↓⟩=|↑⟩，S−|↑⟩=|↓⟩，没有额外 √2，因此交换两位的矩阵元为 J/2。对角纵向项为 JΔzᵢzⱼ/4。',r'\langle\downarrow\uparrow|H|\uparrow\downarrow\rangle=J/2'),
 s('固定扇区的场只加常数','−hΣSz 在此扇区等于一个标量，所以不能靠只求该扇区来寻找跨磁化相变；须比较不同 nup 的最低能量。',r'E_0(h;n_\uparrow)=E_0(0;n_\uparrow)-h(n_\uparrow-L/2)')],
 'L=12、nup=6 得 924，完整空间为 4096。关联再对原点平均利用平移对称，但开放链端部不等价。')
bind(C,['twospins','twospins','free','free','bethe','sector'],'twospins')

C='28-ssh-boundaries'
add(C,'zero','直接解端态并估算有限尺寸劈裂','开链 A₁—B₁—A₂…Bₙ，跃迁 −t₁、−t₂，无交错势；先取半无限。',[
 s('沿用第 24 章已由零能方程求出的递推','该章已在相同切口和 B 子格幅度为零的条件下证明相邻胞比 −r。本节直接采用它，新增任务是确定归一化常数和有限链杂化的前因子。',r'\psi_{A,j+1}=-r\psi_{A,j},\quad r=t_1/t_2'),
 s('用几何级数归一化','|r|<1 才使半无限波函数可归一，首胞概率为 1−|r|²。将振幅幂写成指数得包络长度。',r'\psi_{A,j}=\sqrt{1-|r|^2}(-r)^{j-1},\quad\xi_{\rm edge}=1/\ln|t_2/t_1|'),
 s('计算未抵消的端点，得到杂化前因子','有限 N 时左右包络的归一常数满足 C²=(1−r²)/(1−r²ᴺ)，两态占不同子格而正交。H 作用右态时，内部 A 行按递推相消，只在 A₁ 留 −t₁C(−r)ᴺ⁻¹。再与左态 A₁ 幅度 C 相乘，得 teff；N≫ξ 时 C²→1−r²，二态投影谱给下式。',r't_{\rm eff}=-t_1C^2(-r)^{N-1},\quad|E|\sim|t_2|(1-|r|^2)|r|^N,\quad\delta E=2|E|\quad(N\gg\xi_{\rm edge})')],
 'r=0.5 时幅度每胞乘 −1/2、概率乘 1/4、ξ≈1.443 胞。r→1 时局域长度发散，渐近劈裂估计不适用。')
add(C,'projector','近简并子空间密度为何不受换基影响','选择同一个二态子空间、态归一且正交；必须先确认其空间端部权重。',[
 s('构造子空间投影算符','P=Σa|ψa⟩⟨ψa|，密度为对角元除以子空间维数 2。',r'p_j=P_{jj}/2,\quad\sum_jp_j=\operatorname{Tr}P/2=1'),
 s('显式代入任意酉换基','新态 |φb⟩=Σa|ψa⟩Uab，ΣbUabUc b* =δac，因此投影保持不变。',r'\sum_b|\phi_b\rangle\langle\phi_b|=\sum_{ac}|\psi_a\rangle(UU^\dagger)_{ac}\langle\psi_c|=P'),
 s('分清一个态与两个态的密度','有限链对称/反对称端态各占两端，局域左端态却可在同一子空间线性组合出来；P/2 展示两端平均，而不声称某一个态被选中。',r'p_j=\tfrac12(|\psi_1(j)|^2+|\psi_2(j)|^2)')],
 '近零能并不充分保证是端态；必须同时看边缘概率和体隙。若选择的子空间随参数漏掉一态，投影也会改变。')
add(C,'ricemele','交错势怎样解除 SSH 的保护约束','两带、δ 实数，保护算符 Γ=σz，原来 d=(dx,dy,0)。',[
 s('先检查反对易而非只观察能量','原 ΓH+HΓ=0；加入 δσz 后变为 2δI，因此手征对称被破坏。',r'\{\sigma_z,H_0+\delta\sigma_z\}=2\delta I'),
 s('在已有 SSH 平方能量上加新项','第 20 章已经得到 H₀²=E₀²I。由于 {H₀,σz}=0，(H₀+δσz)²=H₀²+δ{H₀,σz}+δ²I=(E₀²+δ²)I。将旧 E₀² 代入即可，未重算旧色散。',r'E_\pm=\pm\sqrt{t_1^2+t_2^2+2t_1t_2\cos k+\delta^2}'),
 s('构造一条实际不闭隙路径','先增大 |δ|，在 δ≠0 时改变 t₁−t₂ 的正负，再减 δ 回零；最小间隙 2√[(t₁−t₂)²+δ²] 沿途非零。',r'\Delta_{\rm min}=2\sqrt{(t_1-t_2)^2+\delta^2}')],
 '这条路径解释两相在不保留原对称时可以连接；闭合泵浦循环的电荷还需计算二维参数空间的 Chern 数，不能由不闭隙本身给出。')
bind(C,['zero','zero','projector','ricemele'],'zero')

C='29-kitaev-chain'
add(C,'bdg','配对反对称性、Nambu 的一半与体谱','无自旋，实 t、Δ，μ 为化学势；配对写为 Δc†ⱼc†ⱼ₊₁+h.c.。',[
 s('配对只保留反对称矩阵','交换两个产生算符有负号，所以对称配对矩阵不给贡献，必须 Dᵀ=−D。',r'H_{\rm pair}=\tfrac12\sum_{ij}(D_{ij}c_i^\dagger c_j^\dagger+\mathrm{h.c.}),\quad D_{j,j+1}=\Delta'),
 s('把粒子与空穴放入同一二次式','下块 −hᵀ 来自反对易重排，负号与 1/2 消除 Nambu 的重复计算；D†=−D* 保证厄米。',r'\mathcal H_{\rm BdG}=\begin{pmatrix}h&D\\-D^*&-h^T\end{pmatrix},\quad\tau_x\mathcal H_{\rm BdG}^*\tau_x=-\mathcal H_{\rm BdG}'),
 s('只计算本模型的新 Fourier 系数','正常项由左右跃迁给 ξk=−μ−t(eⁱᵏ+e⁻ⁱᵏ)。无自旋配对只保留奇部分：Δ(eⁱᵏ−e⁻ⁱᵏ)=2iΔsink。将这两个系数代入已证 Nambu 二态谱，取正能量；并未照搬 XY 链的 J、γ 系数。',r'E(k)=\sqrt{(\mu+2t\cos k)^2+4\Delta^2\sin^2 k}')],
 '粒子数不守恒，但每个配对改变两粒子，所以宇称守恒。BdG 的 ±E 是冗余，不是两个独立物理准粒子。')
add(C,'invariant','Kitaev 相界和 Z₂ 判据的来源','一维有隙、粒子空穴对称，Δ≠0、t>0；讨论均匀实参数链。',[
 s('两项平方同时为零才闭隙','sink=0 要求 k=0 或 π，再令正常项为零，得到 μ=−2t 或 +2t。',r'E(k)=0\Longleftrightarrow(k,\mu)=(0,-2t)\text{ 或 }(\pi,2t)'),
 s('在这两个动量将 Majorana 矩阵反对称化','2×2 反对称矩阵的 Pfaffian 是其一个非对角元；相差整体相位不改两个点的乘积符号。',r'\mathcal Q=\operatorname{sgn}[\xi(0)\xi(\pi)]=\operatorname{sgn}[(\mu+2t)(\mu-2t)]'),
 s('选两个可解极限定标','|μ|≫t 是在位 Majorana 配对、无端模，Q=+1；μ=0、Δ=t 时配对跨键留端模，Q=−1。保持粒子空穴与能隙不能连续改变离散 Q。',r'\mathcal Q=-1\Longleftrightarrow|\mu|<2t')],
 '临界点 Q 未定义；Δ=0 时正常费米点可无隙，上述有隙拓扑分类条件不满足。',refs=['kitaev'])
add(C,'majorana','把复费米子拆开后逐项检查未配对端模','a=c+c†，b=(c−c†)/i，{aᵢ,aⱼ}=2δᵢⱼ；与本章产生配对项的符号一致。',[
 s('反解并先算在位项','c=(a+ib)/2，n−1/2=iab/2，所以化学势项连接同一点的 a、b。',r'H_\mu=-\frac{i\mu}2\sum_ja_jb_j'),
 s('展开跃迁和配对并按同一顺序重排','本章的正 Δc†ⱼc†ⱼ₊₁ 约定给 aⱼbⱼ₊₁ 系数 −t−Δ，bⱼaⱼ₊₁ 系数 t−Δ。',r'H=\frac i2\sum_j[-\mu a_jb_j+(t-\Delta)b_ja_{j+1}-(t+\Delta)a_jb_{j+1}]'),
 s('在 μ=0、Δ=t 看剩下哪些算符','只剩 −it aⱼbⱼ₊₁ 的跨键配对，开链留 b₁、aL 两个未出现在 H 中的分量。它们合成一个零能复费米自由度，两个端点不是两只独立复费米子。',r'H=-it\sum_{j=1}^{L-1}a_jb_{j+1},\quad f_{\rm edge}=(b_1+ia_L)/2')],
 '若配对改写为 cc+h.c. 或 Δ→−Δ，未配对的 a、b 标签会互换，物理端模数不变。有限链一般有指数小劈裂；单粒子端模不独立证明非阿贝尔编织。')
bind(C,['bdg','bdg','invariant','majorana'],'majorana')

C='30-hubbard-chain'
add(C,'dimer','二聚体的精确解与大 U 展开','两点单条键，H=−tΣσ(c†₁σc₂σ+h.c.)+UΣn↑n↓，半填充两电子，U≥0。',[
 s('沿用已求出的 singlet 跃迁，只新增在位能','第 14 章已固定 Fock 轨道顺序，定义正交基 |S⟩、|D+⟩ 并逐项求得 Ht|S⟩=−2t|D+⟩。这里直接沿用该矩阵元；HU 在两基态中分别给 0、U，因此得到此 2×2 块。其精确对角化不要求 U≫t。triplet 无双占据，且守自旋跃迁不耦合它，能量为零。',r'H_s=\begin{pmatrix}0&-2t\\-2t&U\end{pmatrix}'),
 s('直接代入已证二态通式','第 02 章的 E₁、E₂、v 分别取 0、U、−2t，低根就是 E₀。triplet 能量为零，所以它与 singlet 的精确交换劈裂为 −E₀。',r'E_0=\frac{U-\sqrt{U^2+16t^2}}2,\qquad J_{\rm eff}=\frac{\sqrt{U^2+16t^2}-U}2'),
 s('只在 t/U 小时作展开','U>0 时提出平方根中的 U，用 √(1+x)=1+x/2−x²/8+…，x=16t²/U²。首项与第 14 章二阶虚跃迁结果相符，下一项量化该近似的误差。',r'J_{\rm eff}=\frac{4t^2}U-\frac{16t^4}{U^3}+\cdots'),
 s('先证明能量导数为何给双占据','对 E₀=⟨ψ|H|ψ⟩ 求 U 导数。含 ∂Uψ 的两项由 Hψ=E₀ψ 合并为 E₀∂U⟨ψ|ψ⟩=0；只剩 ⟨∂UH⟩。当前 ∂UH=Σn↑n↓，所以对精确 E₀ 求导即得总双占据。这就是此处需要的 Hellmann—Feynman 关系及其依据。',r'\partial_UE_0=\langle\psi|\partial_UH|\psi\rangle=\sum_i\langle n_{i\uparrow}n_{i\downarrow}\rangle=\tfrac12\left(1-\frac U{\sqrt{U^2+16t^2}}\right)')],
 't=1、U=8 时精确劈裂≈0.472136，首项 0.5 高估约 5.90%。Hellmann—Feynman 要求对固定模型中归一可微本征态求导。')
add(C,'mott','一维半填充 Mott 隙的精确解依据','无限链、零温、最近邻单带、排斥 U>0、半填充；不是高维通用公式。',[
 s('相互作用要求同时量子化电荷与自旋快度','Lieb—Wu 方程来自有自旋费米子的接触散射和周期边界。先指定粒子数和自旋数，再求两类耦合根。',r'e^{ik_jL}=\prod_\alpha\frac{\sin k_j-\lambda_\alpha+iu}{\sin k_j-\lambda_\alpha-iu},\quad u=U/(4t),\quad E=-2t\sum_j\cos k_j'),
 s('热力学根分布给加减粒子阈值','对数 Bethe 方程转成电荷和自旋根密度积分方程；对各自添加粒子的解取能量差，Fourier 解核后得到以下正积分。此积分表示是明确调用的精确解结果。',r'\Delta_c(U)=\frac{16t^2}{U}\int_1^\infty\frac{\sqrt{y^2-1}}{\sinh(2\pi ty/U)}\,dy'),
 s('用积分本身判断任意正 U 的结论','U>0 时 integrand 为正且有限，故电荷隙严格正；弱 U 的主要贡献在 y≈1，展开 √(y²−1)≈√[2(y−1)] 并用 Laplace 积分求指数小隙。',r'\Delta_c\sim\frac8\pi\sqrt{Ut}\,e^{-2\pi t/U}\quad(U/t\ll1)')],
 '完整根方程的自旋部分、基态根分布与自旋无隙结果需 Lieb—Wu 解；本文展开的是如何由精确积分读出“任意 U>0 有电荷隙”。小链未必分辨指数小隙。',kind='精确解的条件与渐近推导',refs=['liebu'])
add(C,'charge','有限链电荷间隔与费米符号的操作来源','固定同一个 L、边界和哈密顿量；能量 E₀(N) 必须是在对应粒子数下的最低能量。',[
 s('加减粒子定义两个化学势','加一个的代价 μ+=E(N+1)−E(N)，减一个的阈值 μ−=E(N)−E(N−1)，相减即电荷间隔。',r'\Delta_c(L)=E_0(N+1)+E_0(N-1)-2E_0(N)'),
 s('非相互作用也有壳层间隔','U=0 时此量等于最低空单粒子能量减最高占据能量。周期 L=6 半填充 ε=−2tcosk，已填到 −t，下一层 +t，给 2t。',r'\Delta_c(L=6,U=0)=t-(-t)=2t'),
 s('从固定轨道顺序产生费米符号','定义 |n⟩=(c†₁)ⁿ¹…(c†M)ⁿᴹ|0⟩。让 cⱼ 穿过左侧已占据产生算符，每次交换带一个负号，连续执行湮灭和产生即可构造跃迁矩阵。',r'c_j|n\rangle=(-1)^{\sum_{i<j}n_i}n_j|n_1,\ldots,0_j,\ldots\rangle')],
 '有限 Δc(L)>0 不单独证明无限系统绝缘；要扫 L、边界和 U=0 基线。改变轨道排序不改谱，却会改变矩阵元中间符号。')
bind(C,['dimer','dimer','mott','charge','charge'],'dimer')
