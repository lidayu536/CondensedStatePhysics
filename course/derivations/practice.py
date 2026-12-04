from . import add,bind,step as s

C='23-experiments'
add(C,'probes','实验信号为什么对应不同理论函数','弱探针、一阶跃迁概率；具体实验还乘矩阵元和仪器响应。',[
 s('时间依赖微扰给跃迁幅度','将 H′ 的矩阵元沿时间积分；长时间极限，振荡积分的模平方每单位时间趋于能量 δ 函数。',r'W_{i\to f}=\frac{2\pi}{\hbar}|\langle f|V|i\rangle|^2\delta(E_f-E_i-\hbar\omega)'),
 s('散射对相应密度的矩阵元加权','动量 q 的密度算符作用于初态，再对末态与热初态求和，得到动态结构因子；弹性部分退回静态结构干涉。',r'S(\mathbf q,\omega)=2\pi\sum_{if}p_i|\langle f|\rho_{\mathbf q}|i\rangle|^2\delta(\omega-(E_f-E_i)/\hbar)'),
 s('热力学导数是另一类测量','热容来自能量随温度变化，磁化来自自由能对场导数；谱峰与热力学异常需借模型才可相互解释。',r'C_V=\partial_TU,\quad M=-\partial_BF,\quad\chi_B=-\partial_B^2F')],
 '这里 δ 的变量是频率，若改能量需相应的 ℏ 因子。实验峰强还含选择定则，未见峰不直接等于未有该态。')
add(C,'oscillations','量子振荡如何量出费米面截面积','准经典闭合轨道、弱散射、可辨朗道量子化；三维选极值截面。',[
 s('磁场使动量轨道面积量子化','半经典轨道相位量子化给 Onsager 条件，γ 包含 Maslov 与可能的 Berry 相位修正。',r'A(E_n)=\frac{2\pi eB}{\hbar}(n+\gamma)'),
 s('固定 EF 时数能级穿越','EF 截面面积近似不随弱 B 变，n 增加 1 对应 1/B 增加固定量。',r'\frac1{B_n}=\frac{2\pi e}{\hbar A(E_F)}(n+\gamma),\quad\Delta(1/B)=\frac{2\pi e}{\hbar A(E_F)}'),
 s('定义逆场振荡的频率','频率是该周期的倒数；三维沿磁场动量积分的驻相点选择极值截面。',r'F=\frac{\hbar}{2\pi e}A_{\rm ext}(E_F)')],
 'F 的单位是 T；不是费米面总表面积。多口袋、磁击穿和强场重构可产生多频率。',kind='半经典量子化应用',refs=['solid'])
add(C,'activation','拟合斜率、激活能与能隙的区别','先假设某温区 ρ=ρ₀ exp(Ea/kBT)，且 ρ₀ 的温度变化可忽略或已建模。',[
 s('取对数将指数变直线','横轴 x=1/T，斜率为 Ea/kB，截距为 lnρ₀。',r'\ln\rho=\ln\rho_0+\frac{E_a}{k_B}x,\quad E_a=k_B\frac{d\ln\rho}{d(1/T)}'),
 s('说明为何 Ea 有时只有半个隙','本征半导体 n≈p∝exp(−Eg/2kBT)，若迁移率变化较慢，电阻率正好反比于浓度。',r'\rho\propto1/n_i\sim e^{E_g/(2k_BT)}\Rightarrow E_a\simeq E_g/2'),
 s('拟合结论必须带上温区与模型','杂质激活、跳跃输运、接触势垒可有其他指数与前因子；比较残差及改变拟合窗口，比只报一个斜率更有判断力。',r'1200\ {\rm K}\times8.61733\times10^{-5}\ {\rm eV/K}=0.103408\ {\rm eV}')],
 '同一个 0.1034 eV 的激活尺度不能独立识别光学隙、Mott 隙或超导隙。需联合模型和不同探针。')
add(C,'inference','从原始读数到材料结论的误差链','均匀样品、已知几何，先以四端电阻转电阻率为例。',[
 s('先写测量量与目标量关系','ρ=RA/ℓ 来自均匀欧姆定律；接触电阻和电流路径不均匀时需修改模型。',r'\rho=\frac VI\frac A\ell'),
 s('微分传播小误差','对数微分给相对变化；若误差独立，可对标准差平方相加，相关误差则要保留协方差。',r'\frac{\delta\rho}{\rho}=\frac{\delta V}{V}-\frac{\delta I}{I}+\frac{\delta A}{A}-\frac{\delta\ell}{\ell}'),
 s('比较多个假设能否产生同一信号','拟合只在已选模型中估参；需要额外温度、场向、频率或独立探针打破参数退化，最后报告条件和不能排除的解释。',r'\text{原始量}\longrightarrow\text{标定与几何}\longrightarrow\text{模型参数}\longrightarrow\text{有条件的结论}')],
 '几何系统误差不会因为多测几次自动消失。Git 保存记录，不替代标定或物理验收。',kind='推断依据')
bind(C,['probes','oscillations','activation','inference'],'activation')

C='24-projects'
add(C,'phononproject','从色散斜率到低温热容的项目链','采用三维线性声学 Debye 近似，所有量保持同一单位与归一化。',[
 s('先在已知色散检查长波极限','一维链给 c=a√(K/M) 是验证 Fourier 和单位的可解入口，不等于直接预测任意三维晶体。',r'c=\lim_{k\to0^+}\omega/k=a\sqrt{K/M}'),
 s('在三维重新计数模式','k 空间球壳乘三极化，固定截止以容纳 3N 模；不能把一维 DOS 代进三维 T³ 公式。',r'D_{3d}(\omega)\propto\omega^2,\quad\int_0^{\omega_D}D\,d\omega=3N'),
 s('用热容幂次反查假设','积分得 T³ 后比较 C/T 对 T² 直线；偏离可能来自电子、光学模、低维色散或温区不够低，需逐项排查。',r'C/T=\gamma+\beta_{\rm ph}T^2')],
 '此项目是跨章节证据链，具体积分与系数见第 07 章；数值斜率与解析量须采用相同的每胞/每体积单位。',kind='综合推导',depends=['06-vibrations/mono','07-phonons/debye'])
add(C,'bandproject','为什么一条色散不足以判断材料','独立电子框架先固定填充、维数、简并与边界。',[
 s('同一条带可对应不同占据','单自旋每带 N 态，若有自旋二重简并则容量 2N；费米能在带内还是隙内，取决于电子数。',r'N_e=\sum_{nk\sigma}f(E_{nk}-\mu)'),
 s('局部曲率不决定总电导','有效质量由二阶导，电导还要加权费米面速度和寿命；折叠能带不改变原有态总数。',r'(m^{*-1})_{ij}=\hbar^{-2}\partial_i\partial_jE,\quad\sigma_{ij}\propto\sum_kv_iv_j\tau_k(-f^{\prime})'),
 s('同谱还可能不同本征态','SSH 交换两键保留 E(k)，却改变固定切口下的绕数和端态；所以项目必须保存本征向量或相关几何量。',r'E^2=t_1^2+t_2^2+2t_1t_2\cos ka')],
 '将“谱、填充、波函数、散射”逐项明确后，才可能对导电与拓扑给出有条件的判断。',kind='综合论证',depends=['10-tight-binding/projection','20-topology/ssh'])
add(C,'sshscan','SSH 链长扫描的理论预测与验收量','开放边界、t₂>t₁>0、δ=0，N 以胞数计，r=t₁/t₂。',[
 s('先从已知键连接写出零能方程','在第 20 章的 SSH 链切口上取 B 子格幅度为零，A 行自动满足；B 行的 Hψ=0 要求 t₁ψn,A+t₂ψn+1,A=0。因此相邻胞比为 −r，迭代给幂包络。rⁿ=e⁻ⁿ⁄ξ 再给长度；0<r<1 正是左端半无限态可归一的条件。',r't_1\psi_{n,A}+t_2\psi_{n+1,A}=0,\quad\psi_{n,A}\propto(-r)^{n-1},\quad\xi=1/\ln(1/r)'),
 s('有限链两端通过重叠杂化','左右零模在有限链不再精确独立，有效二态矩阵的非对角元随 rᴺ 缩小；因此能量成 ±|teff|。',r'H_{\rm edge}\simeq\begin{pmatrix}0&t_{\rm eff}\\t_{\rm eff}^*&0\end{pmatrix},\quad E_\pm=\pm|t_{\rm eff}|,\quad|t_{\rm eff}|\propto r^N'),
 s('选择正确的扫描纵轴','min|E| 是半劈裂，2min|E| 是两态能量间隔，体隙则约为 2(t₂−t₁)；对数斜率预期 ln r，三个点仅作示范。',r'\partial_N\ln\min|E|\simeq\ln r,\quad\Delta_{\rm bulk}=2(t_2-t_1)')],
 'δ≠0 破坏手征对称后，端态能量不必随链长趋零。报告同时保存边界、切口、r、尺寸、精度与原始数据。',kind='数值预测的推导',depends=['28-ssh-boundaries/zero'])
bind(C,['phononproject','bandproject','bandproject','sshscan','sshscan'],'sshscan')
