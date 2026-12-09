"""Grounds for formulas and coordinate conventions used in textbook figures."""
NOTES={
'fixed_end_modes':r'''
<p><strong>图中的波长条件怎样得到：</strong>在连续弦的固定端问题中，位移必须在 x=0 和 x=L 恒为零。可取一个空间正弦模，把原点放在左端；左端条件自动满足，右端给出</p>
\[u_n(x,t)=A_n(t)\sin(k_nx),\qquad
\sin(k_nL)=0\ \Longrightarrow\ k_nL=n\pi.\]
<p>波长是相位增加 2π 的空间距离，所以 kλ=2π。代入刚得到的 k，再解出 λ：</p>
\[\lambda_n=\frac{2\pi}{k_n}=\frac{2L}{n},\qquad n=1,2,3,\ldots.\]
<p>这就是原图从一到四个半波的几何依据。本章原子链使用周期边界，已经推导出的条件是 e<sup>ikL</sup>=1，即 kL=2πm（m 为整数）；它允许整体平移的 k=0 模。固定端弦的条件不同，不能把图中 nπ/L 直接代入周期链的允许波矢表。对于离散链，频率还必须由本章的离散运动方程决定，不能从弦图中假定整条色散都为线性。</p>''',
'mode_ladder':r'''
<p><strong>重列本章沿用的单模振子结果：</strong>对一个角频率为 ω 的正常模，量子化后已有</p>
\[H=\hbar\omega\left(b^\dagger b+\frac12\right),\qquad
b^\dagger b|n\rangle=n|n\rangle,\qquad
E_n=\hbar\omega\left(n+\frac12\right).\]
<p>把占据数从 n 改到 n+1，前后两式相减，得到等间隔的来源：</p>
\[E_{n+1}-E_n
=\hbar\omega\left[(n+1+\tfrac12)-(n+\tfrac12)\right]
=\hbar\omega.\]
<p>因此“增加一个声子”就是把一个选定正常模提升一级。原图的能量纵轴以一个振动量子的能量为单位，基态位于半个量子处。若另一本教材用普通频率 ν，则 hν=ℏω；这是 ω=2πν 与 ℏ=h/(2π) 的换写。不同 n 的波函数被竖直挪到对应能量上，不能把其摆动幅度当成能级修正。第 02 章的振子推导给出这些本征态的依据，本章把它应用到集体正常模。</p>'''
}
