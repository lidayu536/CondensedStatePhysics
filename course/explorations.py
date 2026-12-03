"""Parameter investigations shared by chapters, the workshop and the print book.

Commands use real configuration keys; tools/check_explorations.py validates every
planned point without launching an expensive simulation. Predictions are tasks,
not claims that these new scans have already been run.
"""

WORKSHOP_SECTIONS = [
    ('question', '先把问题变成一个可比较的实验', r'''<p>先读第 22 章的数值方法，再选一个已经学过的模型。第一次只改变一个量：例如在同一二聚化比例下加长 SSH 链。运行前写下预期趋势，运行后比较数据，最后检查这个趋势是否随尺寸、网格或采样设置改变。</p><ol><li><strong>问题：</strong>用一句话提出问题，并指定观测量。</li><li><strong>控制：</strong>列出保持不变的能量单位、边界、填充、随机分布和测量定义。</li><li><strong>预测：</strong>先做一个解析极限或量纲估计。</li><li><strong>运行：</strong>用配置和扫描命令生成独立归档。</li><li><strong>判断：</strong>读逐点 CSV，检查收敛或误差，再写结论与限制。</li></ol><p>下面的 SSH 链长算例已经实际运行；各模型另附的 14 项探究任务供你继续完成，它们的预测需要用自己的扫描结果检验。</p>'''),
    ('parameters', '分清物理参数和计算参数', r'''<div class="table-scroll"><table><thead><tr><th>类别</th><th>例子</th><th>改变后在问什么</th></tr></thead><tbody><tr><td>模型与状态</td><td>J、t、外场、质量、无序、温度、填充</td><td>系统本身如何变化？</td></tr><tr><td>几何</td><td>链长、边界、条带宽度</td><td>有限样品与体性质怎样相连？</td></tr><tr><td>数值控制</td><td>k 网格、求解容差、随机链数、热化和分块</td><td>结果是否算得足够准确？</td></tr></tbody></table></div><p>尺寸既可以是研究对象，也可以是外推控制量；先说明用途。改变 t 后若不同时改变 U，你扫的是 U/t；若所有能量和温度都按相同比例变化，无量纲结果可能保持不变。图中的 E/t、T/J 与配置中的原始能量不能混用。</p><p>固定自旋 1/2、Pauli 系数、晶格连接和 Nambu 顺序属于模型定义。并非所有模型都支持任意边界：例如当前 XY 链采用开放边界，不能凭空加一个 periodic 配置。</p>'''),
    ('commands', '从查看配置到一维、二维扫描', r'''<p>以下命令都在仓库根目录执行。阅读已有图像无需安装依赖；重新计算先执行第一行。</p><pre><code>python -m pip install -r simulations/requirements.txt
python simulations/run.py --model ssh --print-config
python simulations/run.py --model ssh --set cells=16 --set staggered=0.2
python simulations/run.py --model tfim --set solver.tol=1e-10 --print-config
python simulations/run.py --model ssh --set cells=12 --set ratios=[0.6] --set density_ratios=[0.6] --sweep staggered=[0,0.2,0.4]
python simulations/run.py --model ssh --set ratios=[0.6] --set density_ratios=[0.6] --sweep cells=[8,12,16] --sweep staggered=[0,0.2,0.4]</code></pre><p>两条扫描轴产生笛卡尔积：最后一行运行 3×3=9 组实验。每次先选一个模型；<code>--case</code> 与 <code>--model</code> 是同一选项的两种名称。<code>--print-config</code> 只查看一个有效配置，不能同时带 <code>--sweep</code>。</p><p><strong>配置优先级：</strong>本模型默认 config.json → <code>--config</code> 部分或完整 JSON → 重复的 <code>--set</code> → 当前 <code>--sweep</code> 点。嵌套字段用点号，例如 solver.tol。未知字段、类型错误和不合法扇区会被拒绝。</p><p>PowerShell 可直接输入上面的数值数组。复杂对象或字符串放进模型专属 configs/ 下的 JSON 文件，避免终端改写引号。扫描范围可以写显式数组，也可在配置中写范围对象：</p><pre><code>{"ratios": {"start": 0.2, "stop": 1.8, "num": 65, "scale": "linear", "endpoint": true}}</code></pre><p><strong>内层网格与外层扫描：</strong>ratios、temperatures、m 等字段本身就让一次实验画一条曲线；外层 <code>--sweep cells=[8,12,16]</code> 会对三个链长分别重做整条曲线。若只想比较固定二聚化的链长效应，先把 ratios 和 density_ratios 都限制为 [0.6]，否则汇总中的最小能量还对不同二聚化取了最小值。</p>'''),
    ('outputs', '先找原始数据，再看汇总图', r'''<p>自定义配置或扫描若不指定归档名，会按上海时区创建 <code>YYYYMMDD_HHMMSS_parameter_scan</code>。也可使用新的 <code>--run-name 20261203_my_ssh_study</code>；已有探索目录不能覆盖。默认教学图像仍由不带覆盖参数的默认运行维护，探索归档不会自动替换网页中的图像。</p><pre><code>simulations/ssh/results/&lt;new_run&gt;/
  sweep_manifest.json
  data/parameter_sweep_summary_metrics.csv
  figures/parameter_dependence_summary.png
  figures/parameter_dependence_summary.svg
  points/point_0000/
    effective_config.json
    run_manifest.json
    data/...
    figures/...</code></pre><p>非扫描单次运行直接在归档根下保存有效配置、清单、数据与图。数值的一维、二维外层扫描自动绘制汇总图；更高维或非数值扫描轴仍保留汇总 CSV 和每点结果。</p><p>汇总指标可能是一次完整曲线的最小值、最大值或平均值。比如 Ising 的 mean_abs_magnetization 汇总了内层温度网格，不能当作某个温度的磁化。应回到逐温度 CSV，读取 L、T、误差和自相关列。运行清单的 status=complete 表示程序完成，科学结论还需物理检查；默认 validation.json 也不等于所有自定义点都已通过独立验证。</p><p>重放某个点时，把该点保存的 effective_config.json 交给 <code>--config</code>，并用新的归档名。这样不会因以后默认值改变而丢失当时的输入。下方 SSH 算例给出完整命令。</p>'''),
    ('record', '完成一份可以复查的记录', r'''<p>每项探究保留：问题与预测、完整有效配置、运行清单、原始 CSV、带单位的图、至少一项解析或收敛检查，以及说明边界和适用范围的结论。随机模型再记录样本分布、实际种子、误差和自相关处理；固定种子只保证可重放，并不能替代统计误差估计。</p><p>先从小尺寸和少数点调通，再增加分辨率。自旋多体空间会指数增长，不能把链长任意加大。把有意义的配置、说明和教学结果一起用 Git 管理，临时诊断放在 test-results/。新增探索配置放回对应模型的 configs/ 并补 README，避免把不同模型的脚本和结果混在根目录。</p>'''),
]

INVESTIGATIONS = []


def task(key, title, question, controls, command, prediction, readout, checks, extension):
    INVESTIGATIONS.append(dict(key=key, title=title, question=question,
        controls=controls, command=command, prediction=prediction,
        readout=readout, checks=checks, extension=extension))


task('ising_transfer', '一维 Ising：温度曲线怎样响应纵场？',
    '有限温下的平滑响应与真正的临界奇点有什么区别？',
    '固定 J=1、温度网格和无限链转移矩阵定义，只扫 h。这里的外场是纵场，不是 TFIM 的横场。',
    'python simulations/run.py --model ising_1d --sweep h=[0,0.2,0.5]',
    '零场有限温磁化为零，非零纵场产生偏置；零场比热的宽峰本身并不表示有限温相变。',
    'ising_1d_thermodynamics_metrics.csv 的 T、energy_per_site、heat_capacity_per_site、magnetization；关联另读 correlations 表。',
    '检查 h=0 的能量 −J tanh(J/T)。非零场的总关联含 m² 背景，应从 correlation−m² 的长距离衰减讨论关联长度。',
    '另扫 J，并保持 T/J、h/J 不变，检查无量纲曲线是否重合。')

task('tfim_ed', '横场 Ising：最低间隔是哪一种激发？',
    'g=1 附近的尺寸依赖，与有序侧的双态劈裂有什么不同？',
    '固定 J=1、周期边界，比较默认 L=6、8、10；本次只取 g=0.5、1、1.5。',
    'python simulations/run.py --model tfim --set g=[0.5,1.0,1.5]',
    '有序侧 E1−E0 可来自有限环的宇称双态；临界附近的有限尺寸能量尺度随 L 改变。',
    'transverse_ising_finite_size_metrics.csv 同时看 E1_minus_E0、E2_minus_E0、magnetization_x 和 L，不只看汇总最小值。',
    '周期偶数链检查 ED_minus_JW_energy 接近零；这项有限 JW 比较不适用于开放链或奇数环。作 L(E1−E0) 的比较时仍须识别对称扇区，不能将其统一命名为体隙。',
    '在已理解边界的前提下另设 periodic=false 比较开链；逐渐加密 g=1 附近，避免直接拟合很短链的临界指数。')

task('xxz_ed', 'XXZ：固定磁化扇区中的场到底改变什么？',
    '同一 Sz 扇区内改变纵场，会不会改变本征态和关联？',
    '固定 L=8、nup=5、Δ=1、周期边界；总 Sz=nup−L/2=1。nup 指实际向上自旋数。',
    'python simulations/run.py --model xxz --set sizes=[8] --set nup=5 --set delta=[1.0] --set correlation_size=8 --set correlation_delta=[1.0] --sweep h=[0,0.2,0.4]',
    '场项在此扇区是常数 −hSz；总能量移动 −h，能量密度移动 −h/8，同扇区能级差和 Sz 关联应不变。',
    'xxz_ground_state_scan_metrics.csv 的 E0_per_site、sector_gap，与 xxz_spin_correlations_metrics.csv 的 correlation_zz。',
    '比较两场值的能量差与解析常数，先确认求的是同一扇区。这不是任意场下全 Hilbert 空间的基态；全局基态需要比较所有相关 nup。',
    '回到 h=0、nup=null 后扫描 Δ 与尺寸，研究关联趋势；只有偶数 L 的默认扇区才是 Sz=0。')

task('xy_chain', 'XY 链：各向异性怎样打开准粒子隙？',
    'γ=0 的费米点与 γ≠0 的配对能谱有什么差别？',
    '固定 J=1、h=0.3，取三种 γ，开放链尺寸 8、24。当前实现不提供周期 JW 边界开关。',
    'python simulations/run.py --model xy_chain --set gamma=[0,0.5,1.0] --set band_gammas=[0,0.5,1.0]',
    '在 |h|<J 时 γ=0 的连续体色散有零点，γ≠0 在原费米点开隙；有限 k 网格的最小值不一定正好为零。',
    'xy_anisotropy_quasiparticle_bands_metrics.csv 的 k、positive_energy；基态能量表比较 bdg_E0_per_site 与 spin_ED_E0_per_site。',
    '先检查八点自旋 ED 与 BdG 的基态能一致，再增加 k.num 排除错过费米点的离散误差。开放链近零端模与体 Bloch 准粒子隙要分开读。',
    '固定非零 γ 后扫 h 跨过 |h|=J；不要将 XY 的配对各向异性直接解释成 XXZ 的密度相互作用。')

task('ssh_open', 'SSH：端态杂化怎样随链长减小？',
    '固定 t1/t2=0.6 后，近零能量是否近似指数衰减？',
    '固定 t2=1、staggered=0、开放边界；ratios 与 density_ratios 都只取 0.6，扫描胞数。',
    'python simulations/run.py --model ssh --config simulations/ssh/configs/finite_size.json --sweep cells=[8,12,16]',
    '零模包络每跨一胞乘 −0.6；足够长时近零能量尺度约按 0.6 的胞数次方下降，端部权重趋于稳定。',
    'parameter_sweep_summary_metrics.csv 的 cells、min_abs_energy、max_edge_weight；逐点能谱确认近零能级成 ±E 对。',
    '比较 ln(min_abs_energy) 对 cells 的斜率与 ln(0.6)。两端态劈裂约为 2|min_abs_energy|，不是 min_abs_energy 本身。',
    '另扫 staggered 并查看波函数，解释手征对称性破缺后为何不能继续要求零能钉扎。完整已运行结果见参数探索教程的 SSH 算例。')

task('anderson_1d', 'Anderson 链：IPR 的变化来自无序还是尺寸？',
    '一个较大的 IPR 是否足以判断局域化？',
    '固定 t=1、均匀无序分布、目标能量 0、样本种子协议；在一次内层实验比较三个尺寸和三种 W。',
    'python simulations/run.py --model anderson_1d --set sizes=[64,128,256] --set disorder=[0,1,4] --set samples=16 --set wave_disorder=[0,1,4]',
    'W=0 的扩展本征态 IPR 随 1/L 缩小，系数依波形而定；局域长度远小于 L 时，无序态 IPR 对继续增大 L 更不敏感。',
    'anderson_ipr_disorder_samples_metrics.csv 按 L、W 分组，比较样本 mean_ipr_selected_states 的均值与离散；波函数表核对能量和概率。',
    '检查归一化，并增加 samples 评估误差。实际种子含 disorder_index，因此重排 W 列表会改变样本，不能当成配对的同一随机势。',
    '改变 target_energy 研究能量依赖，比较相同能窗；不能凭有限 L 下的交叉曲线宣布一维金属转变。')

task('kitaev_bdg', 'Kitaev：配对变弱后，有限链还像零模吗？',
    '在固定 μ 下，配对和链长怎样影响近零态及端部权重？',
    '固定 t=1、开放边界、μ=0.5，密度图使用同一 μ；比较三种非零 Δ。',
    'python simulations/run.py --model kitaev --set mu=[0.5] --set density_mu=[0.5] --sweep delta=[0.2,0.5,0.8]',
    '非零配对且 |μ|<2t 时处于该模型的拓扑参数区，但有限链端态重叠可产生劈裂，随参数不必单调。',
    'kitaev_bdg_spectrum_edge_weight_metrics.csv 的 energy、edge_weight，与 near_zero_spatial_density 表的空间包络。',
    '检查 BdG 的 ±E 对称及 Nambu 归一化；加大 L 比较重叠。BdG 的 ±E 是粒子空穴冗余，不能照搬 SSH 的 2|E| 作为独立准粒子激发能。',
    '另扫 μ 跨过 ±2t，再比较周期边界；Δ=0 是特殊的非超导极限，不能继续套用有隙拓扑超导的结论。')

task('hubbard_ed', 'Hubbard：有限电荷代价怎样依赖 U/t 与壳层？',
    'U=0 时的非零电荷间隔，怎样与相互作用效应区分？',
    '固定 t=1、周期半填充，分别做 L=4 和 L=6；小环壳层不同，不能简单连线外推。',
    'python simulations/run.py --model hubbard --set L=4 --set nup=2 --set ndown=2 --set U=[0,2,4,8]\npython simulations/run.py --model hubbard --set L=6 --set nup=3 --set ndown=3 --set U=[0,2,4,8]',
    '排斥 U 增大通常抑制双占据；强耦合二聚体的自旋能标趋近 4t²/U。链的有限电荷代价还包含尺寸和壳层影响。',
    'hubbard_chain_charge_cost_metrics.csv 的 finite_charge_cost、double_occupancy_per_site，另用 dimer 表检查强耦合近似。',
    '两种尺寸都先看 U=0。当前加减电子按 add_spin、remove_spin 指定扇区求能，并未自动遍历所有 N±1 扇区；换填充或场景时必须重新核对这一定义。',
    '另改 t 保持 U/t 固定，检查能量按 t 缩放；更大 L 先估固定粒子数空间的组合数，避免盲目增长。')

task('square_lattice', '方格模型：van Hove 峰的高度收敛了吗？',
    't′ 改变费米面，还是直方图分辨率改变了峰高？',
    '固定 t=1、DOS 分箱和 tprime=[0,0.3]，只扫动量网格；这是计算收敛实验。',
    'python simulations/run.py --model square_lattice --sweep k_mesh=[128,256,512]',
    't′=0 时鞍点位于 E=0；增大网格可改善采样，但直方图峰高还受能量分箱宽度限制，不是固定有限常数。',
    'square_lattice_density_of_states_metrics.csv 按 tprime 比较 density_of_states；energy_grid 表检查鞍点和等能线。',
    '检查 DOS 对能量积分约为每个无自旋格点 1 个态。固定分箱比较网格后，再单独改变 dos_edges.num，不能同时改两者后只归因于网格。',
    '扫 contour_tprime 观察等能线，注意它与用于 DOS 的 tprime 列表是独立字段；相同原始能量与相同 E/t 的比较需说明单位。')

task('graphene', '蜂窝模型：子格质量怎样让 Dirac 锥开隙？',
    '路径能带和 Dirac 点局部切线，能否给出一致的带隙？',
    '固定 t=1、三条键等强、bond_length=1；masses 控制路径图，cut_mass 控制局部切线，两者要有意配合。',
    'python simulations/run.py --model graphene --set masses=[0,0.2,0.4] --sweep cut_mass=[0,0.2,0.4]',
    '等强跃迁下 K 点能量为 ±|M|，两带隙为 2|M|；M=0 时小 q 的能量近似线性。',
    'graphene_high_symmetry_bands_metrics.csv 的 mass、positive_energy，与 graphene_dirac_velocity_cut_metrics.csv 的 q、positive_energy。',
    '切线取奇数个对称 q 点以包含 q=0，核对 E+(0)=|M|。linear_limit 只在等强键、K 点、零 cut_mass 时提供对应的无质量参考。',
    '改变 hopping_ratios 研究各向异性；Dirac 点可能离开几何 K 点，Γ—K—M 路径未必经过真实能量极小点，需另定位。')

task('ising_2d_mc', '二维 Ising：采样误差是否被低估？',
    '临界参考温度附近，多跑几倍是否让误差条稳定？',
    '固定零场 J=1、L=8/12、三个温度、三条链，保留每四 sweep 一次记录、每 20 记录分块；只扫生产 sweep 数。',
    'python simulations/run.py --model ising_2d --set sizes=[8,12] --set temperatures=[1.8,2.269185314213022,3.0] --sweep sweeps=[800,1600,3200]',
    '误差大致由独立信息量决定，临界慢化使有效样本数小于记录数；延长运行后中心值应在合理统计波动范围内比较。',
    'ising_2d_monte_carlo_observables_metrics.csv 按 L、T 读取 mean_abs_m、abs_m_stderr、specific_heat_stderr、max_tau_int_saved_records；原始链在 samples 表。',
    '另用更长 burn、不同 seed 和不同 block_size 分别复查。已保存记录数须能被块长整除，且总块数至少 2；thin 不保证独立。短教学运行仍可能低估误差。',
    '最后才做多尺寸峰位与 Binder 分析。非零 h 不再与零场精确临界参考直接比较；这里没有精确提取 Tc 或临界指数。')

task('xy_vortices', '二维 XY：涡旋能量为何近似随 ln L 增长？',
    '在固定相位构型下，刚度 J 是否只改变能量尺度？',
    '固定离散格子、涡旋位置、荷数、尺寸序列及拟合窗口，只扫 J。本例不做热平衡 Monte Carlo。',
    'python simulations/run.py --model xy_2d --sweep J=[0.5,1.0,2.0]',
    '指定角度场不随 J 改变，离散键能严格正比于 J；孤立单位涡旋的连续体大尺寸系数预期接近 πJ。',
    'xy_single_vortex_energy_size_metrics.csv 的 log_L、excess_energy；汇总 vortex_log_energy_slope 与涡旋对的 plaquette charge 表。',
    '先比较 E/J 曲线是否重合，再改变 fit_last_points 与 sizes 检查斜率稳定性。开放边界、格子芯和拟合窗口会导致有限尺寸修正。',
    '改变 single_charge 探索 q² 能标时，核对离散绕行检测到的实际荷数；这些指定构型不足以测定 TBKT。')

task('qwz_chern', 'QWZ：整数 Chern 数也需要收敛检查吗？',
    '有隙点与相边界附近，对离散 Berry 网格的要求有何不同？',
    '固定 t=1，m 取包含闭隙的七点，扫描两组网格列表；curvature_mass 和 strip_mass 保持默认 −1。',
    'python simulations/run.py --model qwz --set m=[-3,-2,-1,0,1,2,3] --sweep chern_meshes=[[15,21],[31,51]]',
    '有隙区域的离散 Chern 数应随加密趋于稳定；m=−2、0、2 闭隙处不定义孤立占据带的有隙分类。',
    'qwz_chern_mass_scan_metrics.csv 比较动态命名的 chern_N* 列和 analytic_bulk_gap；条带表另看边缘权重。',
    '闭隙行应留空，不能填 C=0。整数接近不自动保证已分辨尖锐 Berry 曲率；同时核对解析相区和多网格。列表型扫描轴不会生成数值轴汇总图。',
    '改变 strip_width 研究两边缘杂化，并分别设置 strip_mass 取另一有隙相；质量扫描不会自动重画每个质量的条带。')

task('haldane_chern', 'Haldane：反转复跃迁相位为何翻转拓扑？',
    '保持 M=0，φ 反号时谷质量和 Chern 数怎样变化？',
    '固定 t1=1、t2=0.15、质量网格 mass=[−0.3,0,0.3]，比较中央 M=0 行在 φ=±π/2 时的结果。phase_phi 控制解析相图；phi 控制本次数值质量曲线。',
    'python simulations/run.py --model haldane --set mass=[-0.3,0,0.3] --sweep phi=[-1.5707963267948966,1.5707963267948966]',
    '两谷质量由 M±3√3 t2 sinφ 给出；反转 φ 使 M=0 的 Chern 数翻号。本教程的晶格与 Berry 约定下 φ=+π/2 的下带 C=−1。',
    'haldane_chern_sublattice_mass_metrics.csv 比较 chern_N*、dirac_point_gap；其他 phase_checks 与 phase_map 表分别由独立配置控制。',
    '使用含 K 点的 3 的倍数网格并比较两种密度；靠近谷质量为零处不报告有隙分类。全程固定坐标和联络约定，避免把符号变化误当实现错误。',
    '另扫 M 穿过 ±3√3 t2 sinφ；任意 φ 时谷直接隙不能独立保证全局间接隙，模型省略的标量能移不影响本征态 Chern 数。')

TASKS_BY_KEY = {item['key']: item for item in INVESTIGATIONS}

# Links and explanatory prose use these shared paths; numerical values are read
# from the actual archived CSV at build time, rather than copied into this file.
SSH_ARCHIVE = 'simulations/ssh/results/20261202_ssh_finite_size_scan'
