from . import add,bind,step as s

C='04-crystals'
add(C,'binding','稳定键长为何对应势能极小值','先用两原子的有效势演示；它不是所有化学键的定量理论。',[
 s('同时保留排斥和吸引','以正参数 A、B 和 p>q>0 写一个示意势；远处吸引占优，极短距离排斥占优。',r'V(r)=A r^{-p}-B r^{-q}'),
 s('平衡要求力为零','由力 F=−dV/dr=0 解出候选距离，再检查二阶导数，不能只找驻点。',r'r_0^{p-q}=\frac{pA}{qB},\qquad V^{\prime\prime}(r_0)=qB(p-q)r_0^{-q-2}>0'),
 s('小位移变成弹簧','在 r₀ 附近 Taylor 展开，一次项为零；二次项的系数就是有效弹簧常数。',r'V(r_0+u)=V(r_0)+\tfrac12K u^2+O(u^3),\quad K=V^{\prime\prime}(r_0)')],
 'K 的单位为能量/长度²。真实晶体需要多粒子与电子结构；势能最低结构还可能受压力、温度和熵改变。',kind='模型示范')
add(C,'counting','晶格记账、胞体积与最近邻','给定原始平移矢量和胞内基元；边界上的点按共享数计入。',[
 s('用整数平移生成结构','整数三元组不重复列举布拉菲点，再加胞内标签 α 才列举所有原子。',r'\mathbf R_{\mathbf n}=\sum_i n_i\mathbf a_i,\quad\mathbf r_{\mathbf n\alpha}=\mathbf R_{\mathbf n}+\boldsymbol\tau_\alpha'),
 s('体积来自线性变换的行列式','单位立方体经三列基矢构成的矩阵映射为平行六面体，因此体积为行列式绝对值。立方惯用胞按共享计数。',r'V_c=|\det(\mathbf a_1,\mathbf a_2,\mathbf a_3)|,\quad N_{\rm bcc}=8/8+1=2,\quad N_{\rm fcc}=8/8+6/2=4'),
 s('距离与计数分别计算','FCC 最近邻位移有一个零分量和两个 ±a/2：选择零轴三种，选择符号四种，故有 12 个；长度由勾股定理得出。',r'z_{\rm fcc}=3\times4=12,\qquad d_{\rm nn}=\sqrt{(a/2)^2+(a/2)^2}=a/\sqrt2')],
 '一个原胞含一个布拉菲点，不一定含一个原子。蜂窝的三角平移胞有两个基元原子。')
add(C,'symmetry','对称性究竟保证什么','变换必须保持整个哈密顿量；时间反演对半整数自旋为反幺正且满足 Θ²=−1。',[
 s('把对称操作作用到本征方程','若 UHU⁻¹=H，则 U|ψ⟩ 具有同一能量；若两态不独立，并不能由此推出简并。',r'H|\psi\rangle=E|\psi\rangle\Rightarrow H U|\psi\rangle=E U|\psi\rangle'),
 s('追踪波矢改变','空间平移的本征值是相位，时间反演将 k 变为 −k，因此一般只能联系两个波矢的能量。',r'E_n(\mathbf k)=E_{\bar n}(-\mathbf k)'),
 s('再检查是否回到同一 k','在 k=−k+G 的点，Θ²=−1 保证正交 Kramers 伴态；若另有保持体系的反演 P 且 (PΘ)²=−1，则同一 k 可有双重简并。',r'\langle\psi|\Theta\psi\rangle=0\quad(\Theta^2=-1)')],
 '磁序或磁场可能破坏时间反演。不能只看晶体几何就省略对磁性与自旋轨道耦合的检查。',kind='对称性论证')
bind(C,['binding','counting','counting','symmetry'],'counting')

C='05-reciprocal'
add(C,'dual','倒格矢是平移相位的对偶基','实空间基矢线性独立，采用相位 eⁱᵏ·ʳ。',[
 s('要求每次原始平移相位不变','对所有整数 nᵢ 要求 G·R 为 2π 整数，选取最小独立条件即 aᵢ·bⱼ=2πδᵢⱼ。',r'\exp(i\mathbf G\cdot\mathbf R)=1,\quad \mathbf G=\sum_j m_j\mathbf b_j'),
 s('解三个线性方程','b₁ 必须垂直 a₂、a₃，故平行其叉积；用 a₁·b₁=2π 决定系数。',r'\mathbf b_1=2\pi\frac{\mathbf a_2\times\mathbf a_3}{\mathbf a_1\cdot(\mathbf a_2\times\mathbf a_3)}'),
 s('晶面是相位的等值面','相邻 G·r=2πm 平面的法向距离为 2π/|G|；立方基矢代入即可得到米勒面间距。',r'd_{hkl}=\frac{2\pi}{|\mathbf G_{hkl}|}=\frac{a}{\sqrt{h^2+k^2+l^2}}\quad(\text{立方})')],
 '倒空间胞体积为 (2π)³/Vc；不要漏掉本教程相位约定中的 2π。')
add(C,'interference','晶格峰、峰宽与结构消光','弹性、单次散射，忽略多重散射；fα 是每个散射中心的振幅。',[
 s('先对所有原子相干求和','把 r=R+τα 代入，分别对胞与胞内原子求和，得到两个因子的乘积。',r'A(\mathbf q)=\sum_{\mathbf R,\alpha}f_\alpha e^{i\mathbf q\cdot(\mathbf R+\boldsymbol\tau_\alpha)}=\left(\sum_{\mathbf R}e^{i\mathbf q\cdot\mathbf R}\right)F(\mathbf q)'),
 s('有限链求几何级数','利用 1−eⁱˣ=−2ieⁱˣ⁄²sin(x/2)，N 点晶格和的模平方是两个正弦的比值。峰旁首零点满足 ΔqNa/2=π。',r'\left|\sum_{j=0}^{N-1}e^{iqja}\right|^2=\frac{\sin^2(Nqa/2)}{\sin^2(qa/2)},\quad \Delta q_{\rm zero}=2\pi/(Na)'),
 s('胞内相位还可相消','对 0、a/2 两个相同原子，在 q=2πh/a 处先加振幅，再取模平方。',r'F_h=f[1+(-1)^h],\qquad |F_h|^2=\begin{cases}4|f|^2&h\text{ 偶},\\0&h\text{ 奇}.\end{cases}')],
 '在峰中心用极限得到 N²，不能直接把 0/0 当作零。不同原子的 f 不相同，消光条件会改变。')
add(C,'bragg','Bragg 几何与区边界是同一倒空间条件','弹性波 |kin|=|kout|=2π/λ；θ 是光束与晶面的夹角。',[
 s('计算相邻晶面的程差','入射和出射各多走 d sinθ，两程相加要等于整倍波长。',r'\Delta\ell=2d\sin\theta=n\lambda'),
 s('改写成波矢转移','q 垂直晶面、长度为 2k sinθ，与 n 倍晶面倒格矢 2πn/d 相等，重得 Bragg 定律。',r'|\mathbf q|=2k\sin\theta=2\pi n/d'),
 s('在自由电子能量上找 Bragg 平面','k 和 k−G 的能量相等意味着到 0 与 G 等距，正是倒格点连线的垂直平分面。最近的这些面围成第一 BZ。',r'|\mathbf k|^2=|\mathbf k-\mathbf G|^2\Rightarrow\mathbf k\cdot\mathbf G=G^2/2')],
 '一维 G=2π/a 得边界 ±π/a。k 与 k+G 的平移相位相同，但不允许删除能带标签。')
bind(C,['dual','interference','bragg','bragg'],'interference')

C='06-vibrations'
add(C,'mono','从势能展开到单原子链色散','小位移、同质量 M、最近邻弹簧 K>0、周期边界，a 为原子间距。',[
 s('对每根弹簧计一次势能','位移差改变键长。对 uj 求负梯度，左右两根弹簧各贡献一项。',r'V=\tfrac K2\sum_j(u_{j+1}-u_j)^2,\qquad M\ddot u_j=-\partial V/\partial u_j=K(u_{j+1}+u_{j-1}-2u_j)'),
 s('用平面波消去空间指标','时间二阶导带出 −ω²，左右平移带出 e±ika，公共振幅消掉。',r'-M\omega^2=K(e^{ika}+e^{-ika}-2)=-4K\sin^2(ka/2)'),
 s('取稳定的正频率并展开','小 x 时 sinx≈x；沿 k>0 求导，区边界余弦为零。普通频率还需除 2π。',r'\omega=2\sqrt{K/M}|\sin(ka/2)|,\quad c_s=a\sqrt{K/M},\quad v_g=a\sqrt{K/M}\cos(ka/2)\ (0<k<\pi/a)')],
 'K/M 的量纲为 s⁻²。k=0 的刚性平移不伸缩弹簧，必须是零频。',depends=['04-crystals/binding'])
add(C,'diatomic','双原子链的两条支怎样解出来','每胞两个质量 M₁、M₂，相邻弹簧相同；此处 a 是整个胞长。',[
 s('分别写两种原子的方程','令胞 n 的位移为 u、v 乘 eⁱ⁽ᵏⁿᵃ⁻ωᵗ⁾；每个原子连到一个胞内和一个胞外邻居。',r'\begin{pmatrix}2K-M_1\omega^2&-K(1+e^{-ika})\\-K(1+e^{ika})&2K-M_2\omega^2\end{pmatrix}\binom uv=0'),
 s('行列式为零得到二次方程','用 |1+eⁱᵏᵃ|²=4cos²(ka/2)，把问题化成关于 x=ω² 的二次式。',r'M_1M_2x^2-2K(M_1+M_2)x+4K^2\sin^2(ka/2)=0'),
 s('使用求根公式并检查 Γ 点','除以质量乘积，平方根前的正负号给两支。在 k=0，低支 u=v，高支 M₁u+M₂v=0。',r'\omega_\pm^2=K\left(\frac1{M_1}+\frac1{M_2}\right)\pm K\sqrt{\left(\frac1{M_1}+\frac1{M_2}\right)^2-\frac{4\sin^2(ka/2)}{M_1M_2}}')],
 'M₁=M₂ 时，两支可理解为更短原胞的单原子带折叠；不能把两种 a 的含义混用。')
add(C,'modes','支数、声学零模与结构稳定性','三维自由晶体，每胞 r 个原子；谐力常数来自势能 Hessian。',[
 s('数每个 k 的坐标','每个原子有三个位移分量，故 Fourier 后每个 k 的动力学矩阵为 3r 阶；N 胞有 N 个互异 k。',r'D_{\alpha i,\beta j}(\mathbf k)=\frac{\Phi_{\alpha i,\beta j}(\mathbf k)}{\sqrt{M_\alpha M_\beta}},\quad D e_\nu=\omega_\nu^2 e_\nu'),
 s('将所有原子一起平移','势能仅依赖相对位置，均匀平移不改势能，Hessian 因而有 x、y、z 三个平移零向量。',r'\sum_{\mathbf R,\beta}\Phi_{0\alpha i,\mathbf R\beta j}=0'),
 s('分开声学和胞内相对运动','通常稳定晶体有三条声学支，其余是 3r−3 条光学支。若 Hessian 有负本征值，沿该方向的二次势能下降。',r'N_{\rm modes}=3rN,\quad\delta V=\tfrac12\omega_\nu^2 Q_\nu^2')],
 '额外软模、外部钉扎和二维膜的弯曲支需要单独分析；不能由计数强制所有声学支都严格线性。')
bind(C,['mono','mono','diatomic','modes'],'mono')

C='07-phonons'
add(C,'quantize','正常模量子化与声子能量','先在质量加权坐标对角化稳定谐矩阵；零频平移模单独处理。',[
 s('每个正常模是一只独立振子','正交变换同时保持动能的平方形式，把耦合振子变成独立的 Qν、Pν。',r'H=\sum_\nu\left(P_\nu^2/2+\omega_\nu^2Q_\nu^2/2\right)'),
 s('定义升降算符','选取系数使 [b,b†]=1，反代 Q、P 后交叉项相消。',r'b_\nu=\sqrt{\frac{\omega_\nu}{2\hbar}}Q_\nu+\frac{iP_\nu}{\sqrt{2\hbar\omega_\nu}},\quad H=\sum_\nu\hbar\omega_\nu(b_\nu^\dagger b_\nu+\tfrac12)'),
 s('用 Bose 分布平均','正常模激发数不守恒，平衡化学势为零；零点能与温度无关，不贡献本谐模型的 Cv。',r'U_{\rm th}=\sum_\nu\frac{\hbar\omega_\nu}{e^{\beta\hbar\omega_\nu}-1}=\int d\omega\,D(\omega)\hbar\omega n_B(\omega)')],
 '声子是正常模的量子，不是某个离子。强非谐性时独立模近似会失效。',depends=['02-quantum/oscillator','03-statistics/occupation'])
add(C,'debye','Debye 热容的归一化、积分与 T³ 系数','三维各向同性、三条线性声学支用同一有效声速，截止频率由总模式数 3N 决定。',[
 s('由波矢球壳求频率态密度','每体积 k 空间有 V/(2π)³ 个态，每支 ω=c k，三支累加得到 D∝ω²；用积分为 3N 固定系数。',r'D(\omega)=\frac{9N}{\omega_D^3}\omega^2\ (0<\omega<\omega_D),\qquad\Theta_D=\hbar\omega_D/k_B'),
 s('对热能在固定频率下求导','设 x=ℏω/(kBT)，直接求 ∂nB/∂T 后再换积分变量，不遗漏移动上限。',r'C_V=9Nk_B\left(\frac T{\Theta_D}\right)^3\int_0^{\Theta_D/T}\frac{x^4e^x}{(e^x-1)^2}\,dx'),
 s('低温把上限延至无穷','利用 eˣ/(eˣ−1)²=Σn n e⁻ⁿˣ，逐项积分 x⁴ 得 4!/n⁵，再用 ζ(4)=π⁴/90。',r'\int_0^\infty\frac{x^4e^x}{(e^x-1)^2}dx=24\sum_{n=1}^\infty n^{-4}=\frac{4\pi^4}{15},\quad C_V=\frac{12\pi^4}{5}Nk_B(T/\Theta_D)^3')],
 '低温延长积分的误差指数小；使用了标准数学恒等式 ζ(4)=π⁴/90。线性支在 d 维给 D∝ωᵈ⁻¹、Cv∝Tᵈ；弯曲支不满足此假设。',refs=['stat','solid'])
add(C,'limits','经典极限、实验直线和热导率','谐振子热平衡；电子部分另用低温 Fermi 气体结果；热导使用独立准粒子弛豫近似。',[
 s('单模高温展开','当 βℏω≪1，eˣ−1≈x，每个振子热能趋于 kBT，于是总热容为模式数乘 kB。',r'\hbar\omega n_B\simeq k_BT,\qquad C_V\to3Nk_B'),
 s('把低温两种贡献线性化','电子 γT 与声子 βT³ 相加再除 T，对 T² 作图就得到截距与斜率。此 β 是热容系数而非逆温度。',r'C/T=\gamma+\beta_{\rm ph}T^2,\quad\beta_{\rm ph}=12\pi^4Nk_B/(5\Theta_D^3)'),
 s('热容还不能决定热流','温度梯度使沿速度方向的分布偏离平衡，δn=−τ v·∇T ∂Tn；代入能流，三维各向同性给角平均 vi vj=v²δij/3。',r'\kappa=\frac{1}{3V}\sum_\nu C_\nu v_\nu^2\tau_\nu')],
 '相同热容可有不同 τ 和热导。光学模在低温激发受抑制，在更高温贡献热容；谐近似本身不产生有限散射寿命。',depends=['08-fermi-gas/sommerfeld'])
bind(C,['quantize','quantize','debye','limits'],'limits')
