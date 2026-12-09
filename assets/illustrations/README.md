# 正文结构示意图索引

本目录由 course/visuals/ 的 Python 源码生成，每章一幅，共 36 幅。它们说明几何、自由度、基底或过程；不替代参数化数值计算，也不表示测量数据。各图的适用条件和定量限制写在章节正文图注中。

第 01—07 章以参考教材原图为主要配图；本目录在这些章节的自绘图作为可折叠补充保留，帮助核对本教程的符号和边界约定。教材来源见 [参考图说明](../references/README.md)。

文件按“章节 slug / 稳定英文图 ID.svg”分目录，便于逐模型扩充。不要直接修改生成的 SVG；先修改绘图函数和 SCHEMATICS 元数据，再调用 write_all(root)。所有图均为原生 SVG，不加载网络字体、脚本或外部图片。

重生方法和元数据约定见 [绘图源码说明](../../course/visuals/README.md)。图内标注 diagram-note 的文字属于可隐藏的辅助提示，模型的核心标签始终保留。

| 章节 | 示意图 | 正文小节（从 1 起） | 本地推导键 |
| --- | --- | --- | --- |
| 00-orientation | [有效理论先选能量窗](00-orientation/effective-energy-window.svg) | 2 | scales |
| 01-math | [从格点上的相位看 Fourier 模式](01-math/fourier-phase-lattice.svg) | 3 | fourier |
| 02-quantum | [同一轨道和同一完整态不是一回事](02-quantum/pauli-complete-state.svg) | 4 | spin |
| 03-statistics | [统计先规定每个模式能放多少粒子](03-statistics/fermi-bose-occupation.svg) | 3 | occupation |
| 04-crystals | [布拉菲平移复制整个基元](04-crystals/lattice-and-basis.svg) | 2 | counting |
| 05-reciprocal | [第一布里渊区是倒空间的 Wigner–Seitz 胞](05-reciprocal/reciprocal-wigner-seitz.svg) | 4 | bragg |
| 06-vibrations | [声学支与光学支首先区别在相对运动](06-vibrations/diatomic-relative-motion.svg) | 3 | diatomic |
| 07-phonons | [声子的量子数属于正常模](07-phonons/collective-mode-ladder.svg) | 1 | quantize |
| 08-fermi-gas | [低温热重排主要发生在费米面附近](08-fermi-gas/fermi-sphere-thermal-shell.svg) | 3 | sommerfeld |
| 09-bloch | [Bragg 开隙来自两个分量的混合](09-bloch/bragg-plane-wave-coupling.svg) | 2 | gap |
| 10-tight-binding | [先选轨道，再写轨道之间的矩阵元](10-tight-binding/localized-orbital-hopping.svg) | 1 | projection |
| 11-semiconductors | [比较带边能量，也要比较带边动量](11-semiconductors/direct-indirect-bandgap.svg) | 2 | holes |
| 12-transport | [路径很曲折，净电流来自小的不对称](12-transport/scattering-and-drift.svg) | 3 | drude |
| 13-second-quantization | [用占据数标记一格点的四个局域态](13-second-quantization/local-four-state-basis.svg) | 1 | fock |
| 14-interactions | [两次虚跃迁怎样交换低能自旋](14-interactions/virtual-doublon-exchange.svg) | 4 | exchange |
| 15-magnetism | [磁矩存在与整条链同向是两件事](15-magnetism/ising-domain-wall.svg) | 2 | moments |
| 16-phase-transitions | [关联长度描述方向记忆保留多远](16-phase-transitions/spatial-correlation-domains.svg) | 3 | correlation |
| 17-superconductivity | [磁场在表面附近衰减，深处被排斥](17-superconductivity/meissner-penetration.svg) | 1 | london |
| 18-response | [推迟响应只出现在扰动之后](18-response/retarded-causal-timeline.svg) | 1 | kubo |
| 19-disorder | [散射闭合路径与它的时间反向伙伴](19-disorder/time-reversed-scattering-loop.svg) | 3 | interference |
| 20-topology | [沿参数回路平行比较本征态](20-topology/berry-parameter-loop.svg) | 1 | berry |
| 21-low-dimensional | [比较正、负绕数的序参量纹理](21-low-dimensional/vortex-antivortex-directions.svg) | 3 | vortex |
| 22-numerics | [从基态列表读出矩阵的守恒分块](22-numerics/conserved-sector-matrix.svg) | 1 | matrix |
| 23-experiments | [用坐标变换检验激活型电阻](23-experiments/activation-coordinate-transform.svg) | 3 | activation |
| 24-projects | [用受控比较分离长度效应与参数效应](24-projects/controlled-ssh-length-comparison.svg) | 5 | sshscan |
| 25-ising-transfer | [转移矩阵把整条环的权重拆成相邻键](25-ising-transfer/ising-transfer-ring-bond.svg) | 2 | transfer |
| 26-transverse-ising | [分清相互作用轴与横场轴](26-transverse-ising/longitudinal-bond-transverse-field.svg) | 1 | order |
| 27-spin-chains | [从两自旋翻转看见非对角矩阵元](27-spin-chains/transverse-spin-exchange.svg) | 2 | twospins |
| 28-ssh-boundaries | [SSH 的端点由实际切断哪条键决定](28-ssh-boundaries/fixed-cell-open-cut.svg) | 1 | zero |
| 29-kitaev-chain | [一格点的两个 Majorana 改与邻居配对](29-kitaev-chain/majorana-intercell-pairing.svg) | 4 | majorana |
| 30-hubbard-chain | [把超交换的虚过程写成实际的两态混合](30-hubbard-chain/hubbard-dimer-singlet-mixing.svg) | 2 | dimer |
| 31-square-lattice | [实空间的每类键对应不同的动量依赖](31-square-lattice/square-neighbor-bonds.svg) | 1 | band |
| 32-honeycomb-graphene | [蜂窝的近邻键不是 Bravais 晶格基矢](32-honeycomb-graphene/honeycomb-basis-and-vectors.svg) | 1 | bonds |
| 33-ising-monte-carlo | [单点试翻转只需计算四条受影响的键](33-ising-monte-carlo/metropolis-four-neighbor-flip.svg) | 2 | metropolis |
| 34-xy-bkt | [离散涡旋计数必须先处理相位分支](34-xy-bkt/wrapped-plaquette-winding.svg) | 2 | gradient |
| 35-chern-models | [条带几何把体能隙与边缘传播分开](35-chern-models/chern-strip-bulk-edge.svg) | 3 | edge |

新增章节或模型时，同步添加该章的绘图函数、元数据和相应推导。write_all 会检查章节覆盖、正文小节范围及推导键是否存在，并重写本索引。
