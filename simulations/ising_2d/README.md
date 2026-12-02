# 二维 Ising：真正运行 Monte Carlo

教程对应 [第 33 章](../../chapters/33-ising-monte-carlo.html)。本目录独立管理模型、默认配置、计算、验证与结果。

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
python simulations/run.py --model ising_2d --print-config
python simulations/run.py --model ising_2d
python simulations/run.py --model ising_2d --sweep h=[0,0.1,0.3]
python simulations/validate.py --model ising_2d
```

通过 `--config 路径.json` 加载部分或完整配置，`--set 参数=JSON值` 覆盖；嵌套参数写 `--set solver.tol=1e-10`（仅有 solver 的模型支持）。重复 `--sweep` 进行笛卡尔积扫描；尺寸列表等数组参数可直接用 `--set sizes=[...]` 修改，或用数组的数组作为外层扫描值。

参数优先级：本模型默认 JSON → `--config` 文件 → `--set` → 每个 `--sweep` 点。未知参数、类型错误、非有限值与不支持的配置在计算前拒绝。自定义参数默认创建上海时区时间戳归档；也可显式指定 `--run-name YYYYMMDD_内容英文名`。探索不会替换教程默认索引。

## 参数表

扫描网格可用显式数组，或 `{"start":起点,"stop":终点,"num":点数,"scale":"linear或log","endpoint":true}`。可省略 scale、endpoint，分别默认为 linear、true。数值列表也可用范围对象；整数列表的网格必须生成整数。字符串、坐标矩阵等保持数组。

| 参数 | 默认值 | 含义 |
| --- | --- | --- |
| `J` | `1.0` | 交换/键耦合的能量尺度；本教程取 kB=1 |
| `h` | `0.0` | 外场系数，作用与符号按 model.py；与 J 或 t 使用同一能量单位 |
| `periodic` | `true` | 是否首尾相接；false 为开放边界 |
| `sizes` | `[12,24]` | 需要比较的系统尺寸列表 |
| `temperatures` | `[1.5,1.8,2.05,2.2,2.269185314213022,2.35,2.5,2.8,3.2,3.5]` | 温度值，kB=1；须为正值 |
| `chains` | `3` | 独立 Monte Carlo 链数量 |
| `seed` | `20261202` | 随机流的非负整数主种子，派生方式见下文 |
| `burn` | `800` | 热化 sweep 数 |
| `sweeps` | `1600` | 热化后的测量 sweep 数 |
| `thin` | `4` | 每隔多少 sweep 保存记录 |
| `block_size` | `20` | 每个 jackknife 块包含的保存记录数 |
| `initial` | `"random"` | 初态：random、up 或 down |
| `snapshot_size` | `null` | 构型图使用的尺寸；null 取最大 sizes |
| `snapshot_temperatures` | `[1.5,2.269185314213022,3.5]` | 从温扫中选最近温度画构型；重复最近点合并 |
| `reference_points` | `200` | 零场无限格子参考曲线的采样数 |
| `max_lag` | `100` | 积分自相关估计的最大记录滞后 |
| `window_fraction` | `0.25` | 自相关窗口占保存记录数的最大比例 |
| `variance_floor` | `1e-14` | 近常数序列的数值方差阈值 |

## 物理约定与限制

J>0、kB=1。周期棋盘更新要求偶数 L，开放边界可用奇数 L。每链保存 ceil(sweeps/thin) 条记录，必须能完整分块且总块数至少为 2。种子由 SeedSequence([seed,L,temperature_index,chain]) 派生。h 非零时不画零场精确磁化曲线；短链误差仍可能低估临界慢化。

图轴按标签归一化，CSV 与配置保留实际模型数值。改变参数可能改变适用的物理解释；脚本只执行已实现的模型与计算协议。

## 结果与复现

每次保存 `effective_config.json`、`run_manifest.json`、`data/`、`figures/` 和汇总指标。外层扫描的每个点在 `points/point_0000/` 等独立目录；总表为 `data/parameter_sweep_summary_metrics.csv`，完整索引为 `sweep_manifest.json`。一维、二维数值扫描轴还会生成参数依赖汇总图。

复现时把该次 `effective_config.json` 传回 `--config`，并给出新的归档名。固定随机种子可重现采样序列。模型的固定基准验证不代表任意新参数组已完成物理验收；项目另有 `npm run check:parameters` 检查 14 个模型的非默认配置、二维扫描与复现接口。

共用工具见 [common/README.md](../common/README.md)，全部命令见 [仿真总说明](../README.md)。
