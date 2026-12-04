from . import add,bind,step as s

C='18-response'
add(C,'kubo','线性响应的符号、因果性与谱表示','系统初态为 H₀ 的平衡态，扰动 H′(t)=−f(t)B，保留 f 的一阶项。',[
 s('在相互作用绘景展开时间演化','U≈1−(i/ℏ)∫H′，在 U†AU 中保留交叉项，组合成对易子。',r'\delta\langle A(t)\rangle=\frac i\hbar\int_{-\infty}^{t}dt^{\prime}f(t^{\prime})\langle[A(t),B(t^{\prime})]\rangle_0'),
 s('用阶跃函数表达先因后果','平衡态时间平移不变，响应只依赖时间差；扰动不能在到来前改变期望值。',r'\chi_{AB}(t)=\frac i\hbar\Theta(t)\langle[A(t),B(0)]\rangle_0,\quad\delta A(t)=\int dt^{\prime}\chi_{AB}(t-t^{\prime})f(t^{\prime})'),
 s('插入能量完备基得到涨落关系','对 A=B† 为厄米算符，定义 S(ω)=∫dt eⁱωᵗ⟨A(t)A(0)⟩。谱中初态 m 权重 pm，反向跃迁权重 pn=pm e⁻ᵝℏω，差值给耗散部分。',r'S(-\omega)=e^{-\beta\hbar\omega}S(\omega),\quad\chi^{\prime\prime}(\omega)=\frac{1-e^{-\beta\hbar\omega}}{2\hbar}S(\omega)')],
 '这里 S 未减静态平均，ω=0 可含弹性峰；耗散关系在分布意义成立。若扰动写 +fB 或换 Fourier 约定，需一致修改符号。')
add(C,'spectral','Green 函数、Lorentz 峰与寿命','费米推迟函数 GR(t)=−iΘ(t)⟨{c(t),c†(0)}⟩，能量变换取 ∫dt eⁱᴱᵗ⁄ℏ/ℏ。',[
 s('先计算一个自由模','c(t)=e⁻ⁱξᵗ⁄ℏc，反对易为 1；加 e⁻ηt/ℏ 保证收敛再积分。',r'G_0^R(E)=-\frac i\hbar\int_0^\infty dt\,e^{i(E-\xi)t/\hbar-\eta t/\hbar}=\frac1{E-\xi+i0^+}'),
 s('自能总结相互作用修正','以 Dyson 方程定义 Σ，取谱函数为 −ImG/π。单峰近似 Σ=常实数−iΓ 给 Lorentz 线型。',r'G^R=\frac1{E-\xi-\Sigma^R},\quad A(E)=\frac{\Gamma/\pi}{(E-E^*)^2+\Gamma^2},\quad\int_{-\infty}^{\infty}A(E)dE=1'),
 s('把新的频域宽度与已知寿命联系','令上一行 A(E)=A(E*)/2，分母必须从 Γ² 变为 2Γ²，故两个半高点为 E*±Γ，间距 2Γ。第 14 章已由复极点证明占据寿命为 ℏ/(2Γ)，这里直接沿用；因此 FWHM×τ=ℏ。',r'{\rm FWHM}=2\Gamma,\qquad\tau_{\rm occupation}=\hbar/(2\Gamma)')],
 '真实相关体系可能有多个峰与连续背景，总谱权重受反对易和则约束；单个准粒子峰权重可小于 1。')
add(C,'transport','为什么 DOS 和单粒子寿命仍不足以给电导','弱弹性散射、等方费米面，仅比较寿命的角度权重。',[
 s('谱函数数可用状态','DOS 是对所有 k 的 A(k,E) 求和；没有额外速度或方向信息。',r'D(E)=\sum_k A(k,E)'),
 s('总散射率数所有离开初态的事件','Golden rule 为每个末态给概率 Wkk′，包括几乎不改速度方向的前向散射。',r'\tau_{\rm sp}^{-1}=\sum_{k^{\prime}}W_{kk^{\prime}}'),
 s('电流只损失被改变的前向分量','散射夹角 θ 后沿原电流方向速度剩 cosθ，衰减权重为 1−cosθ；小角散射的电流损失很小。',r'\tau_{\rm tr}^{-1}=\sum_{k^{\prime}}W_{kk^{\prime}}(1-\cos\theta),\qquad\sigma\sim e^2D(E_F)v_F^2\tau_{\rm tr}/d')],
 '复杂能带、强关联或各向异性需要完整顶角和碰撞积分；不能把 ARPES 线宽不加条件地等同输运 τ。')
bind(C,['kubo','kubo','spectral','transport'],'spectral')

C='19-disorder'
add(C,'scales','随机在位能、弹道和扩散的来源','独立粒子、弹性短程无序、常见 Anderson 模型；统计分布和边界是输入。',[
 s('把杂质势投影到局域轨道','保留随机对角矩阵元 εj 是简化；例如宽 W 的均匀分布方差为 W²/12。',r'H=-t\sum_j(c_j^\dagger c_{j+1}+\mathrm{h.c.})+\sum_j\epsilon_j n_j,\quad\langle\epsilon_j^2\rangle=W^2/12'),
 s('碰撞前走直线，碰撞后随机游走','τ 内距离 ℓ=vτ；多步后平均位移为零而均方位移随步数增大。角相关的速度积分给扩散系数。',r'\langle r^2(t)\rangle=2dDt,\quad D=\frac1d\int_0^\infty dt\,\langle\mathbf v(t)\cdot\mathbf v(0)\rangle\simeq v^2\tau/d'),
 s('比较长度决定可见区间','L≪ℓ 是弹道，ℓ≪L≪ξloc 可用扩散；若相干长度 Lφ 足够长且 L≫ξloc，局域化会抑制传输。',r'g(L)\propto e^{-2L/\xi_{\rm amp}}\quad(\text{幅度局域长度约定})')],
 '传输指数的 2 取决于 ξ 定义为幅度还是概率衰减长度。有限去相干会截断量子干涉。')
add(C,'interference','返回路径干涉与一维局域化的论据','无磁场、保持时间反演的普通无自旋短程无序；对称性类别改变时结果也可能改变。',[
 s('路径与反向路径在返回处同相','时间反演使两振幅相等，总概率 |A+A|²=4|A|²，高于忽略交叉项的 2|A|²，增强返回并降低电导。',r'\delta\sigma\propto-\int_\tau^{\tau_\phi}dt\,P(0,t)'),
 s('用扩散核估计长时间贡献','Gaussian 扩散核在原点为 (4πDt)⁻ᵈ⁄²；长时间积分在 d≤2 不收敛，提示微扰的红外失效。',r'P(0,t)=(4\pi Dt)^{-d/2},\quad\delta\sigma_{d=2}\propto-\ln(\tau_\phi/\tau)'),
 s('一维还可写成随机矩阵乘积','离散 Schrödinger 方程给 2×2 传递矩阵。对通常独立非退化随机势，其正 Lyapunov 指数是数学局域化结论的关键输入；它不是由上面的首阶修正单独证明。',r'\binom{\psi_{j+1}}{\psi_j}=\begin{pmatrix}(\epsilon_j-E)/t&-1\\1&0\end{pmatrix}\binom{\psi_j}{\psi_{j-1}},\quad\xi^{-1}=\lim_{L\to\infty}\frac1L\ln\|T_L\cdots T_1\|')],
 '长程相关无序、特殊能量与不同对称性可有例外；教程数值比较的是有限链，不能从一张 IPR 图证明所有态的热力学局域化。',kind='微扰论据与定理边界',refs=['solid'])
add(C,'ipr','IPR 的界、尺度和图像解释','归一波函数，pj=|ψj|²≥0、Σpj=1，L 个格点。',[
 s('用概率平方定义参与尺度','集中在少数点时平方和大，均匀时小；整体相位不影响该量。',r'{\rm IPR}=\sum_{j=1}^L p_j^2'),
 s('用 Cauchy 不等式求下界','(Σpj)²≤(Σ1²)(Σpj²)=L IPR，上界则由 pj²≤pj 得出。',r'1/L\leq{\rm IPR}\leq1'),
 s('比较随 L 的行为','均匀铺在 M 点的概率为 1/M，故 IPR=1/M。延展态 M∝L，局域态 M 在足够长链上趋于常数。',r'{\rm IPR}_{\rm extended}\sim L^{-1},\qquad N_{\rm eff}=1/{\rm IPR}')],
 '20 点均匀态 IPR=0.05。临界与多重分形态可以呈其他尺度幂次，必须扫尺寸而非用单阈值判断。')
bind(C,['scales','scales','interference','ipr'],'ipr')

C='20-topology'
add(C,'berry','Berry 联络为何来自绝热演化','孤立非简并能级、参数缓慢变化、沿路径不闭隙；联络约定 A=i⟨u|∇u⟩。',[
 s('把动态相位先提出','设态为 e⁻ⁱ∫E/ℏ eⁱγ|n(R(t))⟩，代入 Schrödinger 方程并左乘 ⟨n|，E 项抵消。',r'\dot\gamma=i\langle n|\dot n\rangle,\qquad\gamma=\int\mathbf A(\mathbf R)\cdot d\mathbf R'),
 s('检查改变本征向量相位的影响','令 |u⟩→eⁱχ|u⟩，展开导数得到 A→A−∇χ，闭环 γ 只改变 2π 整数。',r'\mathbf A^{\prime}=\mathbf A-\nabla\chi,\quad\boldsymbol\Omega=\nabla\times\mathbf A'),
 s('从联络导数得到投影算符曲率','对 Ax、Ay 交叉求导，混合二阶导相消，余 i(⟨∂xu|∂yu⟩−⟨∂yu|∂xu⟩)。写 P=|u⟩⟨u| 并用 ∂⟨u|u⟩=0，展开 TrP[∂xP,∂yP] 后，沿 |u⟩ 的导数项互消，恰好留下同一差值。',r'\Omega_{xy}=i(\langle\partial_xu|\partial_yu\rangle-\langle\partial_yu|\partial_xu\rangle)=i\operatorname{Tr}P[\partial_xP,\partial_yP]'),
 s('把二态下带代入，留下后文可复用的结果','对 H=d·σ，Pauli 乘法给 (d̂·σ)²=I，故下带投影 P−=(I−d̂·σ)/2。两导数的对易子为 (i/2)(∂xd̂×∂yd̂)·σ；再用 Tr(P−σ)=−d̂，连同前面的 i，得到正号的 1/2。将 d̂=d/|d| 的导数展开，平行于 d 的项与叉积相乘为零。',r'\Omega_-=\frac12\hat{\mathbf d}\cdot(\partial_x\hat{\mathbf d}\times\partial_y\hat{\mathbf d})=\frac{\mathbf d\cdot(\partial_x\mathbf d\times\partial_y\mathbf d)}{2|\mathbf d|^3}'),
 s('为什么面积分能成为整数','在闭合 BZ 面上若 C 非零，不能选全局光滑周期规范；把面分为两片，Stokes 将曲率积分变成接缝的相位绕数。',r'C=\frac1{2\pi}\int_{\rm BZ}\Omega_{xy}\,d^2k=\frac1{2\pi}\oint d\chi\in\mathbb Z')],
 '整数性使用能隙、规范拼接和闭合参数流形；有简并的占据子空间需要非 Abel 联络或投影算符形式。')
add(C,'ssh','SSH 的能谱为什么看不出全部拓扑','每胞 A、B，实 t₁、t₂>0，无交错势；胞内与胞间键及截断固定。',[
 s('沿用 Fourier 投影和二态谱','第 10 章的投影作用到两轨道胞：胞内键给 t₁、跨胞键给 t₂e⁻ⁱᵏᵃ，故 HAB=t₁+t₂e⁻ⁱᵏᵃ。第 02 章通式取两对角为零，直接得 E±=±|HAB|；展开模平方才有下列色散。',r'H(k)=(t_1+t_2\cos ka)\sigma_x+t_2\sin ka\,\sigma_y,\quad E_\pm=\pm\sqrt{t_1^2+t_2^2+2t_1t_2\cos ka}'),
 s('把复平面轨迹与绕数联系','q=t₁+t₂eⁱᵏᵃ 是中心 t₁、半径 t₂ 的圆。相位净变化为 0 或 2π，取决于原点是否在圆内。',r'\nu=\frac1{2\pi}\int_{-\pi/a}^{\pi/a}dk\,\partial_k\arg q(k)=\begin{cases}1&t_2>t_1,\\0&t_1>t_2.\end{cases}'),
 s('交换两键保留谱却改变固定切口的端态','能量只含两键平方和及乘积，所以交换不变；相位圆的中心与半径却互换。端态的零能递推在第 28 章独立计算。',r'\sigma_zH\sigma_z=-H,\quad\Delta_{\rm bulk}=2|t_2-t_1|')],
 '绕数相对所选胞与切口定义；改变胞的标签而不改变物理切口，不能凭标签创造或删除端态。',depends=['28-ssh-boundaries/zero'])
add(C,'hall','Chern 数怎样进入量子 Hall 电导','二维能隙、占据带完全填充，独立电子、零温和弱直流场。约定电子电荷 −e。',[
 s('先写清波包作用量的依据','平面波的正则项为 ℏk·ṙ；前文的几何相位 γ=∫A·dk 乘 ℏ 是作用量中的新增项。电子势能为 −eφ，故减能量给下式。这里采用孤立带、局域静电势及一阶绝热近似；未计带间跃迁。',r'L=\hbar\mathbf k\cdot\dot{\mathbf r}+\hbar\mathbf A(\mathbf k)\cdot\dot{\mathbf k}-\varepsilon(\mathbf k)+e\phi(\mathbf r)'),
 s('对 r 与 k 分别做 Euler—Lagrange 变分','r 的变分给 ℏk̇=e∇φ=−eE。kᵢ 的变分给 ℏṙᵢ=∂ᵢε−ℏ(∂ᵢAⱼ−∂ⱼAᵢ)k̇ⱼ；反对称导数正是曲率，写成叉乘即可。相比第 10 章，第二项就是几何相位引入的修正。',r'\dot{\mathbf r}=\hbar^{-1}\nabla_k\varepsilon-\dot{\mathbf k}\times\boldsymbol\Omega,\quad\hbar\dot{\mathbf k}=-e\mathbf E'),
 s('全满带普通速度相互抵消','只剩反常速度；j=−e∫ṙ d²k/(2π)²，按 jx=σxyEy 定义得到 Chern 系数。',r'\sigma_{xy}=-\frac{e^2}{\hbar}\sum_{n\in\rm occ}\int\frac{d^2k}{(2\pi)^2}\Omega_n=-C\frac{e^2}{h}'),
 s('说明常见正负号差别','若改定义 σyx=jy/Ex，则 σyx=+Ce²/h。教材中写 σH=Ce²/h 必须说明使用的张量分量和 Berry 约定。量子化的幅值为 |C|e²/h。',r'\sigma_{yx}=-\sigma_{xy}=C e^2/h')],
 '本教程 Chern 数的正负遵循 A=i⟨u|∂u⟩；实验还需明确载流子、磁场、电压接线。部分填充金属一般不量子化。',depends=['20-topology/berry'],refs=['hall'])
add(C,'landaulevels','朗道能级与每级简并度怎样数出来','二维抛物带、均匀 B>0、电子电荷 −e，忽略 Zeeman，矩形面积 A=LxLy。',[
 s('选规范把二维问题化为一维振子','选 A=(0,Bx,0)，y 方向平面波有 py=ℏky；完成平方，振子中心随 ky 移动。',r'H=\frac{p_x^2}{2m}+\frac{(\hbar k_y+eBx)^2}{2m}=\frac{p_x^2}{2m}+\tfrac12m\omega_c^2(x-x_0)^2,\quad\omega_c=eB/m,\quad x_0=-\hbar k_y/(eB)'),
 s('直接使用已推导的谐振子谱','不同中心的振子频率相同，因此能量不依赖 ky，产生宏观简并。',r'E_n=\hbar\omega_c(n+\tfrac12),\quad n=0,1,\ldots'),
 s('只数中心落在样品内的态','y 周期边界给 Δky=2π/Ly，故中心间距为 Δx₀=2πℏ/(eBLy)。Lx 除以中心间距给每个自旋分辨能级的态数。',r'N_{\rm LL}=\frac{eBL_xL_y}{2\pi\hbar}=\frac{eBA}{h},\quad\nu=\frac{n_{2d}h}{eB}')],
 'B<0 时频率和态数用 |B|；边缘附近振子受边界影响产生色散。简并度等于总磁通除 h/e，平台宽度还需无序等机制。',refs=['hall'],depends=['02-quantum/oscillator'])
bind(C,['berry','ssh','ssh',['berry','hall','landaulevels']],'ssh')

C='21-low-dimensional'
add(C,'liquid','一维低能为什么是集体密度波','一维守粒子数、平移不变、无相关开隙扰动的低能区；先看无自旋模型。',[
 s('只保留两处费米点附近的态','将场写成左右运动的慢变分量，线性化 ε；左右密度的对易代数使二次密度哈密顿量等价于 Bose 波。',r'\psi(x)\simeq e^{ik_Fx}\psi_R(x)+e^{-ik_Fx}\psi_L(x),\quad\varepsilon_{R/L}\simeq\pm\hbar v_Fq'),
 s('把前向散射吸收到刚度参数','两共轭密度相位场 φ、θ 的最低梯度项系数用 v、K 表示；非相互作用无自旋费米子 K=1。',r'H=\frac{\hbar v}{2\pi}\int dx\,[K(\partial_x\theta)^2+K^{-1}(\partial_x\phi)^2]'),
 s('解耦合运动方程','共轭关系将两条一阶时间方程合成波动方程，所以低能密度激发 ω=v|q|。有自旋且满足相应条件时可分成电荷与自旋两个速度。',r'(\partial_t^2-v^2\partial_x^2)\phi=0,\quad\omega=v|q|')],
 '此处是有效场论推导路径；特殊填充的 Umklapp、配对、无序或自旋隙可改变相。没有声称所有一维链都为 Luttinger 液体。',kind='低能有效理论',refs=['tfim','spinchain'])
add(C,'phasefluctuation','二维为何是幂律关联而不是固定相位','忽略自由涡旋的二维 Gaussian 相位场，刚度 ρs，短距截止 a。',[
 s('由均分定理求每个动量的涨落','H=ρs∫(∇θ)²/2 在 Fourier 空间独立，故关联核为 kBT/(ρsq²)。',r'\langle\theta_q\theta_{-q}\rangle=\frac{k_BT}{\rho_s q^2}'),
 s('计算相位差而不是单点绝对相位','相位差方差带有 2(1−cosq·r)，角积分和 1/r 到 1/a 的径向区间产生 ln(r/a)。',r'\langle[\theta(r)-\theta(0)]^2\rangle=\frac{2k_BT}{\rho_s}\int\frac{d^2q}{(2\pi)^2}\frac{1-\cos(\mathbf q\cdot\mathbf r)}{q^2}\simeq\frac{k_BT}{\pi\rho_s}\ln(r/a)'),
 s('Gaussian 随机变量的指数平均','由生成函数 ⟨eⁱX⟩=e⁻⟨X²⟩/²，得到相位关联幂律，指数随温度和重整化刚度变化。',r'\langle e^{i[\theta(r)-\theta(0)]}\rangle\sim(a/r)^\eta,\quad\eta=k_BT/(2\pi\rho_s)')],
 'ρs 在长距离应为重整化刚度。自由涡旋增殖后，单纯 Gaussian 推导失效，关联转为有限长度。')
add(C,'vortex','涡旋能熵竞争和 BKT 温度条件','二维相位场，绕数 q，系统线尺寸 L、涡芯截止 a；先估算孤立涡旋。',[
 s('把相位绕行解代入梯度能','θ=qϕ 给 |∇θ|=|q|/r，面积元 r dr dϕ，故积分为对数。',r'E_v=E_{\rm core}+\pi\rho_s q^2\ln(L/a)'),
 s('数涡芯可放置的位置','约有 (L/a)² 个位置，Boltzmann 熵为 kB ln位置数。q=±1 最先便宜。',r'S_v\simeq2k_B\ln(L/a),\quad F_v=E_{\rm core}+(\pi\rho_s-2k_BT)\ln(L/a)'),
 s('用长距离刚度而非裸 J 判断','对数系数变号提示单涡旋增殖；考虑涡旋对屏蔽后，临界条件用 ρs(Tc⁻)，给普适跃变。',r'\rho_s(T_c^-)=2k_BT_c/\pi,\quad\eta_c=1/4')],
 '能熵比较给临界机制，裸刚度直接代入不提供精确晶格 Tc。完整 RG 的输入与流方程见第 34 章。',depends=['34-xy-bkt/rg'])
add(C,'landauer','一维每个通道的电导量子如何出现','理想接触、弹性相干输运、左右库化学势相差 eV；每个通道暂不含自旋简并。',[
 s('计算单向态的入射通量','一维每长态密度 dk/(2π)，速度 v=(1/ℏ)dE/dk，两者相乘恰为 dE/h。',r'\frac{dk}{2\pi}v=\frac{dE}{h}'),
 s('左入和右入净流相减','每个能量的传输概率 Tn(E) 乘两个库的占据差，再乘电荷。',r'I=\frac e h\sum_n\int dE\,T_n(E)[f_L(E)-f_R(E)]'),
 s('在线性低温极限取费米能处','fL−fR≈eVδ(E−EF)，积分后每个完美通道贡献 e²/h。',r'G=\frac{e^2}{h}\sum_nT_n(E_F),\quad G_{\rm spin\ pair}=2e^2/h')],
 '三个自旋简并完美通道给 6e²/h≈232.4 μS；三个不含简并的通道给 116.2 μS。通道如何数必须明确。')
bind(C,['liquid','phasefluctuation','vortex','landauer'],'landauer')

C='22-numerics'
add(C,'matrix','有限矩阵的正确性与变分界','精确给定矩阵和边界；“精确对角化”仅指该有限问题。',[
 s('先验证算符与基底','厄米性保证实谱；固定粒子数扇区的大小来自挑选占据位置的组合数。',r'H=H^\dagger,\quad\dim\mathcal H_{N_\uparrow,N_\downarrow}=\binom L{N_\uparrow}\binom L{N_\downarrow}'),
 s('本征解应满足方程和归一化','用相对残差、正交性和迹检查，而非只比较打印的能量。',r'r_n=\frac{\|Hv_n-E_nv_n\|}{\|H\|+|E_n|},\quad v_m^\dagger v_n=\delta_{mn},\quad\sum_nE_n=\operatorname{Tr}H'),
 s('截断子空间给能量上界','任意归一向量展开于完整本征基，期望值为能量的概率加权和，最低不低于 E₀。Lanczos 在 Krylov 子空间作此极小化。',r'\langle v|H|v\rangle=\sum_n|a_n|^2E_n\ge E_0,\quad\mathcal K_m=\operatorname{span}\{v,Hv,\ldots,H^{m-1}v\}')],
 '小残差不保证找到了全空间基态，仍须比较守恒扇区和初值；能量收敛也不保证所有关联函数收敛。')
add(C,'methods','截断误差、符号问题与多体近似','分别说明各算法保留什么；不同方法不共享同一种误差控制。',[
 s('Schmidt 分解给 MPS 截断依据','把系数矩阵做 SVD，保留最大的 χ 个奇异值。Eckart—Young 定理保证这是二范数下最佳秩 χ 近似。',r'|\psi\rangle=\sum_\alpha s_\alpha|\alpha_L\rangle|\alpha_R\rangle,\quad\epsilon_{\rm disc}=\sum_{\alpha>\chi}s_\alpha^2'),
 s('Monte Carlo 的有符号权重需要重加权','以 |w| 采样时，真实平均为带 sign 的平均之比；分母很小会放大统计噪声。',r'\langle O\rangle=\frac{\langle O\,\operatorname{sign}w\rangle_{|w|}}{\langle\operatorname{sign}w\rangle_{|w|}}'),
 s('明确不同近似删除的结构','平均场丢弃关联涨落；DMFT 保留局域随频率自能、忽略非局域部分；DMRG 用有限 χ 逼近态，需扫 χ 和检查丢弃权重。',r'\Sigma_{ij}(\omega)\simeq\delta_{ij}\Sigma_{\rm loc}(\omega)\quad(\text{单点 DMFT})')],
 '能量变分界适用于明确的变分态，不自动适用于所有近似。符号问题的严重度随模型、基底、温度与尺寸变化。',kind='算法依据与数学定理应用')
add(C,'dft','从密度变分到 Kohn—Sham 方程','给定电子相互作用和外势，先考虑非简并基态；精确泛函存在性与实际近似泛函分开。',[
 s('同密度不同外势导致矛盾','假设 v、v′ 有同一基态密度但不同基态，分别用另一态作试探，严格 Rayleigh 不等式相加得到 E+E′<E+E′。差一个常数的势是允许的。',r'E<E^{\prime}+\int(v-v^{\prime})n,\quad E^{\prime}<E+\int(v^{\prime}-v)n'),
 s('约束搜索定义普适泛函','在所有产生 n 的反对称态中最小化 T+W，再对密度最小化；粒子数用 μ 作 Lagrange 乘子。',r'F[n]=\min_{\Psi\to n}\langle\Psi|T+W|\Psi\rangle,\quad E_0=\min_n\{F[n]+\int vn\}'),
 s('用非相互作用轨道计算主要动能','定义 Exc=F−Ts−EH，EH 是经典 Coulomb 能。对正交轨道变分并对角化约束矩阵，得到 KS 方程。',r'\left[-\frac{\hbar^2\nabla^2}{2m}+v+v_H+v_{xc}\right]\phi_i=\epsilon_i\phi_i,\quad n=\sum_{i\in\rm occ}|\phi_i|^2,\quad v_{xc}=\delta E_{xc}/\delta n')],
 '定理没有给出便宜的精确 Exc。实际泛函、基组和 k 网格都有误差；KS 本征值一般不等于所有加减粒子激发能。',kind='变分推导与存在性定理',refs=['dft'])
add(C,'evidence','参数扫描、误差和结论的可追溯性','先指定观测量、预测、控制变量及有限计算的验收条件。',[
 s('区分模型参数和数值参数','J、U、边界描述物理问题；尺寸、网格、步长、采样量影响近似精度。每次只比较已明确控制的变化。',r'O_{\rm num}=O_{\rm target}+\delta_{\rm size}+\delta_{\rm discretization}+\delta_{\rm statistical}'),
 s('用已知极限检查算法','检查单位、对称性和解析点，然后改变尺寸或精度。两个共用同一错误公式的实现相符不能作为独立证明。',r'\delta O(h)\simeq c h^p\quad\Rightarrow\quad\delta O(h/2)\simeq2^{-p}\delta O(h)'),
 s('保存解释所需的全部条件','保存完整有效配置、种子、软件版本、方法、原始数据和图像。若预测是指数关系，先画对数再检查斜率及适用区间。',r'O(L)\sim A e^{-L/\xi}\Rightarrow\ln O=\ln A-L/\xi')],
 '上式的误差和只是来源示意，并非默认独立正态可相加的统计误差。收敛检验与物理模型的真实性是不同问题。',kind='研究方法')
bind(C,['matrix','matrix','methods','dft','evidence','evidence'],'matrix')
