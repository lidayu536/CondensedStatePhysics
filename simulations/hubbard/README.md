# Hubbard：二聚体与六点链的电荷代价

教程对应 [第 30 章](../../chapters/30-hubbard-chain.html)。本目录独立管理模型、默认配置、计算、验证与结果。

## 文件入口

| 文件 | 用途 |
| --- | --- |
| [config.json](config.json) | 统一入口使用的全部可调运行参数默认值 |
| [model.py](model.py) | Hamiltonian 与模型可观测量；函数参数由运行配置传入 |
| [run.py](run.py) | 参数校验、扫描、绘图、关键指标 |
| [validate.py](validate.py) | 固定解析与小系统基准，独立于探索配置 |
| [results/20261202_classic_lattice_models/run_manifest.json](results/20261202_classic_lattice_models/run_manifest.json) | 默认教学运行清单 |
| `results/20261202_classic_lattice_models/effective_config.json` | 该次实际完整配置快照 |
| `results/<日期_内容>/` | 单次探索或参数扫描的独立归档 |

## 运行、覆盖与扫描

以下命令从仓库根目录执行：

```powershell
python simulations/run.py --model hubbard --print-config
python simulations/run.py --model hubbard
python simulations/run.py --model hubbard --sweep t=[0.8,1.0,1.2]
python simulations/validate.py --model hubbard
```

通过 `--config 路径.json` 加载部分或完整配置，`--set 参数=JSON值` 覆盖；嵌套参数写 `--set solver.tol=1e-10`（仅有 solver 的模型支持）。重复 `--sweep` 进行笛卡尔积扫描；尺寸列表等数组参数可直接用 `--set sizes=[...]` 修改，或用数组的数组作为外层扫描值。

参数优先级：本模型默认 JSON → `--config` 文件 → `--set` → 每个 `--sweep` 点。未知参数、类型错误、非有限值与不支持的配置在计算前拒绝。自定义参数默认创建上海时区时间戳归档；也可显式指定 `--run-name YYYYMMDD_内容英文名`。探索不会替换教程默认索引。

## 参数表

扫描网格可用显式数组，或 `{"start":起点,"stop":终点,"num":点数,"scale":"linear或log","endpoint":true}`。可省略 scale、endpoint，分别默认为 linear、true。数值列表也可用范围对象；整数列表的网格必须生成整数。字符串、坐标矩阵等保持数组。

| 参数 | 默认值 | 含义 |
| --- | --- | --- |
| `t` | `1.0` | 最近邻跃迁能量；CSV 保留模型能量，图轴按标签归一化 |
| `L` | `6` | 有限格点数；二维 Ising 为每边格点数 |
| `periodic` | `true` | 是否首尾相接；false 为开放边界 |
| `nup` | `3` | 固定向上粒子/自旋数；XXZ 的 null 表示每尺寸的半填充扇区 |
| `ndown` | `3` | 向下自旋费米子数 |
| `add_spin` | `"up"` | 加粒子扇区的自旋：up 或 down |
| `remove_spin` | `"down"` | 减粒子扇区的自旋：up 或 down |
| `U` | `[0.0,1.0,2.0,4.0,6.0,8.0,12.0]` | 链的 Hubbard 在位相互作用列表 |
| `dimer_U` | `{"start":0,"stop":12,"num":100}` | 二聚体解析比较的 U 网格 |
| `strong_coupling_min_ratio` | `1.0` | 仅在 U/t 不小于此值时画强耦合近似 |
| `solver` | `{"tol":1e-11,"seed":137,"dense_cutoff":32,"maxiter":null}` | 稀疏求解器：tol 容差、seed 初始向量种子、dense_cutoff 稠密阈值、maxiter 迭代上限或 null |

## 物理约定与限制

轨道顺序固定为先 up 后 down。链可改 L、边界和填充；加减粒子代价属于所选自旋扇区，不能自动替代对所有 N±1 扇区取最低值。二聚体比较保持两点开放、半填充。

图轴按标签归一化，CSV 与配置保留实际模型数值。改变参数可能改变适用的物理解释；脚本只执行已实现的模型与计算协议。

## 结果与复现

每次保存 `effective_config.json`、`run_manifest.json`、`data/`、`figures/` 和汇总指标。外层扫描的每个点在 `points/point_0000/` 等独立目录；总表为 `data/parameter_sweep_summary_metrics.csv`，完整索引为 `sweep_manifest.json`。一维、二维数值扫描轴还会生成参数依赖汇总图。

复现时把该次 `effective_config.json` 传回 `--config`，并给出新的归档名。固定随机种子可重现采样序列。模型的固定基准验证不代表任意新参数组已完成物理验收；项目另有 `npm run check:parameters` 检查 14 个模型的非默认配置、二维扫描与复现接口。

共用工具见 [common/README.md](../common/README.md)，全部命令见 [仿真总说明](../README.md)。

## 独立教学参数研究（2026-12-08）

新增 [study.py](study.py) 与 [studies/README.md](studies/README.md)，用于本次补充教学图；它们复用本目录的 `model.py`，与上方默认案例配置和结果分开。

本次实际运行保存在 [results/20261208_illustrated_parameter_study/](results/20261208_illustrated_parameter_study/)。其中包含 PNG/SVG、原始与汇总 CSV、`effective_config.json`、`run_manifest.json` 和独立 `validation.json`。网页只读 [../study_catalog.json](../study_catalog.json)，普通构建不会重算。

从仓库根目录执行：

```powershell
python simulations/studies.py --model hubbard --validate-only
python simulations/studies.py --model hubbard --config simulations/hubbard/results/20261208_illustrated_parameter_study/effective_config.json --run-name 20261208_replay_parameter_study
```

重放必须使用新归档名；入口拒绝覆盖已有目录。`--config` 也接受只包含要修改字段的部分 JSON，未知参数、类型错误与非有限数在写入前拒绝。教学参数研究的最新索引与 14 个默认案例索引独立；同一模型的新研究只更新前者。
