"""Local, collapsible grounds for the reference curves in archived studies."""

NOTES={
'ssh':('zero',r'''
<p><strong>先重列已得到的零能递推：</strong>在开放、无交错势的 SSH 链上，令 r=t₁/t₂，左端的 A 子格幅度满足</p>
\[a_{j+1}=-r a_j,\qquad a_j=(-r)^{j-1}a_1,\qquad 0\lt r\lt 1.\]
<p>平方后，每前进一胞，概率乘 r²。把这个半无限链形状截在 N 胞并重新归一化，使用有限几何和：</p>
\[\sum_{j=1}^N r^{2(j-1)}=\frac{1-r^{2N}}{1-r^2},
\qquad p_{A_j}^{(L)}=\frac{1-r^2}{1-r^{2N}}r^{2(j-1)}.\]
<p>右端对应的 B 子格包络是左端的镜像。图中几何参考取这两种归一包络的等权平均，所以每端各占总概率的一半；它不是任意一条有限链本征态的精确解析式。</p>
<p>把左端递推代回有限链 Hamiltonian，内部键的贡献彼此抵消；最后一胞留下的边界残差与 rᴺ 成正比。因此远离临界、N 足够大时，端态杂化能量预期带有 rᴺ 尺度。图中虚线只用最长链的数值固定竖向位置，再检验斜率。数值图的点仍来自完整有限矩阵，不能用参考线代替对角化，也不能把此能量等同于体隙。</p>'''),
'anderson_1d':('ipr',r'''
<p><strong>为什么 W=0 参照不恰好是 1/L？</strong>前文的定义为</p>
\[\mathrm{IPR}=\sum_{j=1}^L|\psi_j|^4,\qquad \sum_{j=1}^L|\psi_j|^2=1.\]
<p>1/L 对应每点概率完全相同。开放、干净的最近邻链是驻波：在 Hψ=Eψ 的差分方程中试代 sin(kj)，利用 ψ₀=ψ<sub>L+1</sub>=0，得到 k=nπ/(L+1)。再用相邻正弦之和的恒等式与归一化，得到</p>
\[-t(\psi_{j-1}+\psi_{j+1})=E\psi_j,\quad
\psi_j=\sqrt{\frac{2}{L+1}}\sin\frac{n\pi j}{L+1},\quad E=-2t\cos\frac{n\pi}{L+1}.\]
<p>具体的归一化依据是 sin²x=(1−cos2x)/2。对 j=1,…,L 求和；非平凡单位根的几何和给出 Σcos(2kj)=−1，因此 Σsin²(kj)=(L+1)/2，前面的平方根因子由此确定。</p>
<p>本研究只用偶数 L。此时 2n≠L+1，第二个单位根和同样给出 Σcos(4kj)=−1。把四次方化成余弦，再逐项求和：</p>
\[\sin^4x=\frac{3-4\cos2x+\cos4x}{8},\qquad
\sum_{j=1}^L\sin^4(kj)=\frac{3L+4-1}{8}=\frac{3(L+1)}8.\]
<p>乘以归一化因子的四次方，便得到图中黑色标记的精确开放链参照：</p>
\[\mathrm{IPR}_{W=0}=\frac4{(L+1)^2}\frac{3(L+1)}8
=\frac3{2(L+1)}.\]
<p>它仍随 L 按 1/L 衰减，只是驻波的非均匀空间形状改变了系数。误差条由不同无序实现的 IPR 计算：先取样本均值，再以样本标准差除以样本数平方根，估计均值的标准误；它不包含有限尺寸系统误差。</p>'''),
'tfim':('spectrum',r'''
<p><strong>先重列无限 Pauli 链的色散：</strong>前文在 Jordan—Wigner 映射与配对对角化后得到</p>
\[\epsilon_k=2J\sqrt{1+g^2-2g\cos k},\qquad J\gt0,\quad g\geq0.\]
<p>固定 g，根号内部在 cos k 最大时最小；无限链允许 k=0，所以</p>
\[\Delta_{\mathrm{bulk}}=\min_k\epsilon_k
=2J\sqrt{(1-g)^2}=2J|1-g|.\]
<p>这就是虚线的来源。有限周期自旋链却先在 2ᴸ 个态组成的空间求全部本征能，再排序计算 E₁−E₀；其允许动量与费米宇称边界条件相关。在有序区，最低两态还可能是宏观双态之间的微小隧穿劈裂。因此有限最低两态差与无限体准粒子隙不要求处处相等。临界附近还应比较多个尺寸，不能只看一条曲线的最小点。</p>'''),
'hubbard':('dimer',r'''
<p><strong>重列二聚体已建立的 singlet 矩阵：</strong>以单占据 singlet 与对称双占据态为基底，固定两电子：</p>
\[H_s=\begin{pmatrix}0&-2t\\-2t&U\end{pmatrix},\qquad
\det(E-H_s)=E(E-U)-4t^2=0.\]
<p>解二次方程，取较低根。triplet 的能量为零，所以交换劈裂是零减去低根：</p>
\[E_0=\frac{U-\sqrt{U^2+16t^2}}2,\qquad
J_{\mathrm{eff}}=-E_0=\frac{\sqrt{U^2+16t^2}-U}2.\]
<p>当 U&gt;0 且 t/U 很小时，提出根号中的 U，并用 √(1+x)=1+x/2+…，就得到 4t²/U 的首项。它是大 U 近似；图中不把它外推到 U=0。</p>
<p>双占据曲线也沿用本章已证的能量导数关系：归一化本征态求导时，含态导数的两项合并为 E₀∂<sub>U</sub>⟨ψ|ψ⟩=0，只留下 ⟨∂<sub>U</sub>H⟩。对上面的低根求导：</p>
\[D=\sum_{i=1}^2\langle n_{i\uparrow}n_{i\downarrow}\rangle
=\frac{\partial E_0}{\partial U}
=\frac12\left(1-\frac{U}{\sqrt{U^2+16t^2}}\right).\]
<p>上面这些公式给出参考线；数值点则在全部六个固定粒子数 Fock 态中计算能量和双占据期望值，因而可以相互核对。D 是两点总和，不能直接当作单个格点的双占据。</p>'''),
'graphene':('dirac',r'''
<p><strong>重列子格矩阵及已证的谷展开：</strong>最近邻结构因子为 f(k)=Σ<sub>ℓ</sub>e<sup>ik·δℓ</sup>；前文三条键的相位相消给出 f(K)=0，而一阶展开给出 |f(K+q)|≈3a<sub>CC</sub>|q|/2。</p>
\[h(\mathbf k)=\begin{pmatrix}M&-t f(\mathbf k)\\-t f^*(\mathbf k)&-M\end{pmatrix},
\quad\det(E-h)=E^2-M^2-t^2|f|^2=0.\]
<p>解这个特征方程就得到上下带。将谷中心 f(K)=0 代入并相减，便得到质量扫描参照：</p>
\[E_\pm=\pm\sqrt{M^2+t^2|f|^2},\qquad
E_+(K)-E_-(K)=2|M|.\]
<p>再令 M=0，只保留前文的一阶结构因子，就得到灰虚线所用的无质量近似：</p>
\[E_\pm(K+\mathbf q)\simeq\pm\frac{3ta_{\mathrm{CC}}}{2}|\mathbf q|.\]
<p>实际点线对完整结构因子矩阵求本征值，因而在远离 K 时可偏离一阶直线。带隙中只出现 |M|，所以这张能谱图无法区分质量符号，更不能单靠开隙宣布非零 Chern 数。</p>'''),
'qwz':('links',r'''
<p><strong>重列本章的 Berry 约定：</strong>A=i⟨u|∇u⟩，有隙占据带的 Chern 数是曲率对整个 Brillouin 区的积分：</p>
\[C=\frac1{2\pi}\int_{\mathrm{BZ}}\Omega_{xy}\,dk_x\,dk_y.\]
<p>数值图使用相邻归一本征向量的重叠相位构成格点链变量。记 e<sub>μ</sub> 为一个网格步长，在一个正向小方格上依次相乘：</p>
\[U_\mu(k)=\frac{\langle u(k)|u(k+e_\mu)\rangle}
{|\langle u(k)|u(k+e_\mu)\rangle|},\quad
W(k)=U_x(k)U_y(k+e_x)U_x(k+e_y)^*U_y(k)^*.\]
<p>每个顶点的任意本征态相位在进入和离开该点时相消，因此 W 不依赖这些相位选择。细网格下，重叠的相位约为 −A·Δk，于是 Arg W 约为负的曲率通量。该负号与本教程的 A 约定一致：</p>
\[\overline{\Omega}_{xy}(k)=\frac{-\operatorname{Arg}W(k)}{\Delta k_x\Delta k_y},
\qquad C_{\mathrm{mesh}}=-\frac1{2\pi}\sum_k\operatorname{Arg}W(k).\]
<p>热图画每个小方格的平均曲率，积分后才给 C，局部颜色不等于 C 本身。相图区用多个网格检查整数是否稳定；它们在图上重合，正表示这些测试点已收敛到相同整数。</p>
<p>QWZ 的三分量已在正文给出：d=(t sin kₓ, t sin kᵧ, m+t cos kₓ+t cos kᵧ)。闭隙要求三个分量同时为零；前两项使两个动量各取 0 或 π，代入第三项得到 m/t=−2、0、2。这些点上占据带不再与另一带分离，所以图中留空，不给它们强行指定 C。</p>''')
}
