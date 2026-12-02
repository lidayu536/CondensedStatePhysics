# 一维、二维经典格点模型数值实例

这是教程随附的教学计算。所有图像确实由本目录脚本运行产生，PNG、SVG、CSV 和元数据均纳入 Git。无需安装 Python 包就能在 HTML 中阅读；安装环境仅用于重跑和修改参数。

## 运行

重跑需要 Python 3.11+（本次环境为 3.11.5）。在仓库根目录运行：

```powershell
python -m pip install -r simulations/requirements.txt
python simulations/run.py
python simulations/validate.py
npm run build
```

单独重跑一个实例：

```powershell
python simulations/run.py --case ssh_open
python simulations/run.py --case ising_2d_mc
```

`python simulations/run.py --help` 列出全部 13 个案例名称。参数写在各函数附近和 `catalog.json` 中，默认结果目录为 `results/20261202_classic_lattice_models/`，包含描述性英文命名的 `figures/`、`data/` 与运行清单。需要保存另一轮结果，可传 `--output simulations/results/日期_内容说明`；目录必须位于 simulations/ 内。

每次运行保留固定种子、算法参数和库版本；脚本重跑会更新所选案例的输出及清单，不删除其他案例。图像使用 Matplotlib 绘制，配中文 HTML 说明、英文轴标签，方便矢量导出和离线放大。字体或浮点库版本不同可能影响图形字节与最后几位数值，解析检查使用容差。

## 案例与方法

| 名称 | 方法与输出 | 特别要检查 |
| --- | --- | --- |
| `ising_transfer` | 转移矩阵、无限链热容和关联 | 有限环与无限链不同 |
| `tfim_ed` | L=6,8,10 稀疏对角化，有限谱和极化 | Pauli 约定、宇称、双态劈裂 |
| `xxz_ed` | XXZ 固定 Sz 关联及 XY 完整自旋/BdG 对照 | S=σ/2、磁化扇区 |
| `ssh_open` | 开链谱、端部权重、近零子空间密度 | 晶胞截断与简并换基底 |
| `anderson_1d` | 三尺寸、32 随机样本的 IPR | 随机分布、有限尺寸与样本误差 |
| `kitaev_bdg` | BdG 谱与端模密度 | Nambu 排序、厄米和粒子空穴对称 |
| `hubbard_ed` | 二聚体解析间隔、六点环电荷代价 | 费米符号、自由环壳层基准 |
| `square_lattice` | 二维等能线与 DOS | 分箱、k 网格与归一化 |
| `graphene` | 完整高对称路径和 K 点斜率 | 键长、布拉菲常数、胞内规范 |
| `ising_2d_mc` | Metropolis 磁化、比热与构型 | 热化、分块、自相关、有限尺寸 |
| `xy_vortices` | 指定构型的整数涡旋与能量标度 | 不把静态能量图当温扫相图 |
| `qwz_chern` | Chern、曲率与开放条带边缘谱 | 符号约定、随机相位、网格与闭隙点 |
| `haldane_chern` | 谷质量相界和数值 Chern | 有向次近邻、周期胞规范与谷点 |

## 数值约定

- 所有长度按格点或模型定义的晶格单位计；能量以 t 或 J 为单位，kB=1，具体参数在每个案例中说明。
- TFIM 使用 Pauli 矩阵；XXZ 使用 S=σ/2。不要跨模型直接复用系数。
- 费米轨道顺序先全部 ↑ 格点、再全部 ↓ 格点。Kitaev Nambu 顺序先全部粒子分量、再全部空穴分量。
- Berry 联络为 A=i⟨u|∂u⟩，二维方向为 kx、ky 正向。归一化内积链的 Wilson 回路相角与这一约定的曲率相差负号；本项目在求和时明确处理。
- QWZ 的 m=−2,0,2 以及 Haldane 谷质量为零处，报告闭隙，不定义单占据带的有隙 Chern 分类。

## Monte Carlo 误差与边界

二维 Ising 使用偶数周期方格 L=12、24，每温度三条独立随机链。每链热化 800 sweep，再运行 1600 sweep，每四个 sweep 记录一次；一个 sweep 更新每种颜色一次，也就是一整格的更新机会。种子为 `20261202+100000*L+1000*temperature_index+chain_index`。

误差采用 20 个已保存记录一块的 jackknife，并与独立链均值离散度比较取较大者。代码还估计 |m| 的积分自相关时间。这个较短的教学运行仍可能低估临界慢化，不能据此精确拟合 Tc 或临界指数；更严肃研究应增加链长与尺寸，检查分块稳定性和不同初态，必要时使用簇更新。

XY 案例计算的是指定涡旋构型的离散键能与绕行数，没有进行热平衡温度扫描，因此没有由数值提取 TBKT。

## 独立验证

`validate.py` 检查 10 组物理关系并写入 `validation.json`：转移矩阵对全枚举、TFIM 对 Kronecker/有限 JW、XX 自由极限、SSH 特殊点、BdG 对称与零模、Hubbard 精确二聚体/自由环、蜂窝几何、Chern 的符号/规范/解析曲率、Metropolis 对 4×4 精确枚举，以及全部数据和图像完整性。

图像的生成不等于推导出了实际材料结论。对应章节逐一解释可以读出什么、哪些推断需要更多计算。参考资料位于教程各章和 `resources.html`。
