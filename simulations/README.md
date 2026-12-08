# 一维、二维经典格点模型数值实例

每个模型有独立子目录，代码、README 与结果放在一起；多个模型共用的算法放进 `common/`。默认教学运行的 **14 个模型实例、15 组 PNG/SVG 图像、31 个 CSV 数据表**均已实际运行并纳入 Git。离线阅读无需安装科学计算环境。

## 目录约定

```text
simulations/
├── README.md              总入口、模型索引、新增模型方法
├── run.py                 配置加载、覆盖、单模型与笛卡尔积扫描
├── validate.py            自动发现检查，验证全量输出
├── catalog.json           教程默认运行索引（生成）
├── validation.json        全量验证报告（生成）
├── requirements.txt       共用的锁定依赖
├── common/                通用输出、线性代数、几何和统计
├── ssh/                   具体模型；其他目录结构相同
│   ├── README.md
│   ├── __init__.py
│   ├── config.json        默认参数（统一入口读入）
│   ├── model.py           模型定义
│   ├── run.py             CASE 元数据与 run(output, config)
│   ├── validate.py        validate() 独立科学检查
│   └── results/
│       └── 20261202_classic_lattice_models/
│           ├── figures/   PNG 与同名 SVG
│           ├── data/      原始 CSV
│           ├── effective_config.json
│           ├── run_manifest.json
│           └── validation.json
└── …                      其余模型见下表
```

结果始终放在所属模型 `results/` 内，归档名为 `YYYYMMDD[_HHMMSS]_english_content_label`。仿真根目录不混放不同模型的图像和数据。

## 参数图研究

在原有默认案例之外，`studies.py` 统一运行六项补充研究，`study_catalog.json` 记录实际图像及插入章节的位置；网页构建只读它。SSH、Anderson、TFIM、Hubbard、蜂窝、QWZ 各有自己的 `study.py`、`studies/` 配置目录，以及 `results/20261208_illustrated_parameter_study/` 归档。共七组新增 PNG/SVG 图，含各图数据和独立验证。

```powershell
python simulations/studies.py --model all
python simulations/studies.py --model ssh
python simulations/studies.py --validate-only
```

具体配置文件名以各模型 README 为准；也可把自己的部分 JSON 交给 `--config`，未覆盖字段取该研究默认值，未知字段拒绝。物理参数、扫描点、尺寸、采样/种子、网格与求解器容差均在对应研究配置中；模型所用的算符约定仍由模型定义确定。

运行会创建新日期目录，已有归档名拒绝覆盖；`--run-name YYYYMMDD_english_label` 可以指定新名。每项保留完整有效配置、配置摘要、软件版本、输出清单、指标和验证结果。新运行更新补充研究索引，不改十四例默认索引 `catalog.json`。复现已保存结果时，`--config` 指向该归档的 `effective_config.json`。图像读图说明与有限尺寸、采样及闭隙限制一起放在正文，入口见 [参数图目录](../models.html#study-gallery)。

## 运行

需要 Python 3.11+；本次使用 Python 3.11.5。以下命令从仓库根目录运行：

```powershell
python -m pip install -r simulations/requirements.txt
python simulations/run.py
python simulations/validate.py
npm run build
```

只运行、验证一个模型：

```powershell
python simulations/run.py --model ssh
python simulations/validate.py --model ssh
```

`--model` 接受目录名；`--case` 为同一选项的别名，继续接受原有案例名称，例如 `--case ssh_open`。`--help` 列出自动发现的全部模型。

保存另一轮扫描：

```powershell
python simulations/run.py --model ssh --run-name 20261202_boundary_scan
```

结果写入 `ssh/results/20261202_boundary_scan/`，不切换教程默认索引。默认归档的重跑会更新该模型清单与 `catalog.json`，保留其他模型结果。旧版全局 `--output` 参数由 `--run-name` 代替。

图像由 Matplotlib 生成，英文轴标签配中文网页读图说明。参数、种子、软件版本及输出列表保存在模型归档清单中，完整有效配置另存 effective_config.json。图形字节或浮点末位可能随环境改变；物理检查使用数值容差。

## 配置、优先级与参数扫描

每个模型的 `config.json` 是运行默认值的唯一来源。物理参数、尺寸、填充、边界、网格、随机种子、采样和求解器设置均从配置传入；底层函数的可选默认值服务直接调用和固定解析基准，不覆盖统一入口传入的参数。模型定义中的 Pauli 约定、晶格连接方式和解析常数不作为任意旋钮。

优先级：默认配置 → `--config` 部分/完整 JSON → `--set` → 扫描点的覆盖。`--config`、`--set`、`--sweep` 只用于单个模型，避免把一种模型的参数误传给其他模型。

```powershell
python simulations/run.py --model ssh --print-config
python simulations/run.py --model ssh --set cells=16 --set staggered=0.2
python simulations/run.py --model tfim --set solver.tol=1e-10
python simulations/run.py --model ssh --config simulations/ssh/configs/finite_size.json --sweep cells=[8,12,16]
python simulations/run.py --model ssh --set cells=12 --sweep t2=[0.8,1.0,1.2] --sweep staggered=[0,0.2,0.4]
```

PowerShell 中简单数值数组可按上例书写。含空格、JSON 对象或字符串的值建议放进配置文件，以免旧版 PowerShell 改写引号。范围字段可以是显式数组或 `{"start":0.2,"stop":1.8,"num":65}`；scale 可为 linear/log，endpoint 控制是否包含终点。数值列表如 sizes 也可用范围对象，生成整数参数时网格值必须为整数；扫描整个列表参数可使用数组的数组。

单次运行保存完整 `effective_config.json`、执行状态、配置摘要、指标、图像、数据与软件版本。外层扫描的各点分别存到 `points/point_0000/`；顶层有 `sweep_manifest.json`、`data/parameter_sweep_summary_metrics.csv`，数值一维/二维轴自动绘制参数依赖图。更高维或非数值轴仍保留全部原始数据与逐点图像。

带自定义配置、覆盖或扫描时，不指定 run-name 会按上海时区创建 `YYYYMMDD_HHMMSS_parameter_scan`。自定义结果不能使用默认教学归档名；已有探索目录不覆盖。无覆盖的默认命令仍可重建教学结果。复现时把保存的有效配置交给 `--config` 并使用新归档名。

[SSH 尺寸依赖实例](ssh/configs/README.md) 附已运行结果与具体读图说明。可修改参数范围继续探索。面向初学者的完整教学流程见 [参数探索教程](../explore.html)，包含已运行 SSH 算例和 14 个逐模型任务；每个任务也附在对应章节的数值图后。新增或改变参数时，同步维护 course/explorations.py 中的任务及正文说明，并运行 npm run check:explorations 验证教程命令。

```powershell
npm run check:parameters
```

此检查实际运行 14 个模型的非默认小系统，检查种子复现、物理关系、参数校验、配置优先级、二维扫描与保存配置的重放。报告放在 test-results/，不改教学索引。

## 模型索引

XXZ 与 XY 链各自独立，便于分别扩充。

| 模型目录与说明 | 兼容案例名称 | 内容 |
| --- | --- | --- |
| [ising_1d](ising_1d/README.md) | `ising_transfer` | 一维 Ising：转移矩阵、热容与关联 |
| [tfim](tfim/README.md) | `tfim_ed` | 横场 Ising：有限链能隙与量子涨落 |
| [xxz](xxz/README.md) | `xxz_ed` | XXZ：基态能量与自旋关联 |
| [xy_chain](xy_chain/README.md) | `xy_chain` | XY 链：自旋矩阵与自由配对映射 |
| [ssh](ssh/README.md) | `ssh_open` | SSH 开链：端态与有限尺寸劈裂 |
| [anderson_1d](anderson_1d/README.md) | `anderson_1d` | Anderson 链：随机波函数与 IPR |
| [kitaev](kitaev/README.md) | `kitaev_bdg` | Kitaev 链：BdG 谱与端部零模 |
| [hubbard](hubbard/README.md) | `hubbard_ed` | Hubbard：二聚体与六点链的电荷代价 |
| [square_lattice](square_lattice/README.md) | `square_lattice` | 二维方格：费米面与 van Hove 峰 |
| [graphene](graphene/README.md) | `graphene` | 蜂窝模型：Dirac 锥与子格质量 |
| [ising_2d](ising_2d/README.md) | `ising_2d_mc` | 二维 Ising：真正运行 Monte Carlo |
| [xy_2d](xy_2d/README.md) | `xy_vortices` | 二维 XY：涡旋对与对数能量 |
| [qwz](qwz/README.md) | `qwz_chern` | QWZ：数值 Chern 数与边缘谱 |
| [haldane](haldane/README.md) | `haldane_chern` | Haldane：谷质量与拓扑相图 |

## 新增模型

1. 新建 `simulations/<english_model_name>/`，添加 `README.md`、`__init__.py` 和全部默认参数的 `config.json`。
2. 在 `model.py` 定义模型和可观测量。专属物理代码留在模型内；通用算法可从 `simulations.common` 导入。
3. 在 `run.py` 导出 `CASE`、`run(output, config)` 与 `validate_config(config)`，参照 [SSH 实例](ssh/run.py)。元数据包括唯一 `key`、`title`、`chapter`、`method`、`reading`、`limits`；parameters 由实际配置生成，可用 `order` 控制顺序。
4. 用 `output.data(name, header, rows)` 写 CSV、`output.figure(name, figure)` 保存 PNG/SVG。文件名描述具体物理内容，路径由统一入口按模型分配。
5. 在 `validate.py` 导出 `validate()`，通过解析极限、独立构造或对称性检查返回指标字典，失败时抛出异常。
6. 执行 `python simulations/run.py --model <english_model_name>` 和对应验证。目录自动发现，**无需修改中心模型列表**。为教学模型提供对应章节，在 `course/` 章节的 `simulations` 列表中加入案例 key，再全量验证、重建和检查。

共用工具见 [common/README.md](common/README.md)，项目职责见 [维护指南](../docs/README.md)。

## 数值约定

- 所有长度按格点或模型定义的晶格单位计；能量以 t 或 J 为单位，kB=1，具体参数在每个案例中说明。
- TFIM 使用 Pauli 矩阵；XXZ 使用 S=σ/2。不要跨模型直接复用系数。
- 费米轨道顺序先全部 ↑ 格点、再全部 ↓ 格点。Kitaev Nambu 顺序先全部粒子分量、再全部空穴分量。
- Berry 联络为 A=i⟨u|∂u⟩，二维方向为 kx、ky 正向。归一化内积链的 Wilson 回路相角与这一约定的曲率相差负号；本项目在求和时明确处理。
- QWZ 默认 t=1 时的 m=−2,0,2 以及 Haldane 谷质量为零处，报告闭隙，不定义单占据带的有隙 Chern 分类。

## Monte Carlo 误差与边界

二维 Ising 使用偶数周期方格 L=12、24，每温度三条独立随机链。默认配置每链热化 800 sweep，再运行 1600 sweep，每四个 sweep 记录一次；一个 sweep 更新每种颜色一次，也就是一整格的更新机会。种子由 `SeedSequence([seed,L,temperature_index,chain_index])` 派生，主种子默认为 20261202；实际种子随样本保存。

误差采用 20 个已保存记录一块的 jackknife，并与独立链均值离散度比较取较大者。代码还估计 |m| 的积分自相关时间。这个较短的教学运行仍可能低估临界慢化，不能据此精确拟合 Tc 或临界指数；更严肃研究应增加链长与尺寸，检查分块稳定性和不同初态，必要时使用簇更新。

XY 案例计算的是指定涡旋构型的离散键能与绕行数，没有进行热平衡温度扫描，因此没有由数值提取 TBKT。

## 独立验证

统一入口自动发现模型的 `validate.py` 并运行 `validate()`。当前为 **14 组模型检查与 1 组输出检查，共 15 组**。全量报告写到 [validation.json](validation.json)，模型检查同时写入各自默认归档的 `validation.json`。单独验证一个模型不覆盖全量报告。

包括 Ising 全枚举、有限 JW、自旋/BdG 完整谱、SSH 特殊点、BdG 对称、Hubbard 二聚体、蜂窝几何、Chern 符号/规范/网格、Monte Carlo 小系统基准，以及结果路径和原始数据完整性。
