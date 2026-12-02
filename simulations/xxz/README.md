# XXZ：基态能量与自旋关联

教程对应 [第 27 章](../../chapters/27-spin-chains.html)。本目录独立管理模型、默认配置、计算、验证与结果。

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
python simulations/run.py --model xxz --print-config
python simulations/run.py --model xxz
python simulations/run.py --model xxz --sweep J=[0.8,1.0,1.2]
python simulations/validate.py --model xxz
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
| `sizes` | `[8,10]` | 需要比较的系统尺寸列表 |
| `nup` | `null` | 固定向上粒子/自旋数；XXZ 的 null 表示 nup=floor(L/2) |
| `delta` | `{"start":-0.8,"stop":2,"num":29}` | XXZ 的无量纲各向异性扫描，或 Kitaev 的 p 波配对能量，依模型定义 |
| `correlation_size` | `10` | 关联函数所用链长 |
| `correlation_delta` | `[0.0,1.0,2.0]` | 独立计算关联的 XXZ 各向异性列表 |
| `max_distance` | `null` | 最大关联距离；null 时按关联链长取一半 |
| `solver` | `{"tol":1e-11,"seed":137,"dense_cutoff":32,"maxiter":null}` | 稀疏求解器：tol 容差、seed 初始向量种子、dense_cutoff 稠密阈值、maxiter 迭代上限或 null |

## 物理约定与限制

S=σ/2 固定，内部 bit=0 表示 Sz=+1/2；nup 按实际向上自旋数计数。nup 选择固定磁化扇区，不能据此宣称所有参数下的全局基态。开放链的关联平均不跨边界。

图轴按标签归一化，CSV 与配置保留实际模型数值。改变参数可能改变适用的物理解释；脚本只执行已实现的模型与计算协议。

## 结果与复现

每次保存 `effective_config.json`、`run_manifest.json`、`data/`、`figures/` 和汇总指标。外层扫描的每个点在 `points/point_0000/` 等独立目录；总表为 `data/parameter_sweep_summary_metrics.csv`，完整索引为 `sweep_manifest.json`。一维、二维数值扫描轴还会生成参数依赖汇总图。

复现时把该次 `effective_config.json` 传回 `--config`，并给出新的归档名。固定随机种子可重现采样序列。模型的固定基准验证不代表任意新参数组已完成物理验收；项目另有 `npm run check:parameters` 检查 14 个模型的非默认配置、二维扫描与复现接口。

共用工具见 [common/README.md](../common/README.md)，全部命令见 [仿真总说明](../README.md)。
