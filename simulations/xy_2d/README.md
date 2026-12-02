# 二维 XY：涡旋对与对数能量

教程对应 [第 34 章](../../chapters/34-xy-bkt.html)。本目录独立管理模型、默认配置、计算、验证与结果。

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
python simulations/run.py --model xy_2d --print-config
python simulations/run.py --model xy_2d
python simulations/run.py --model xy_2d --sweep J=[0.8,1.0,1.2]
python simulations/validate.py --model xy_2d
```

通过 `--config 路径.json` 加载部分或完整配置，`--set 参数=JSON值` 覆盖；嵌套参数写 `--set solver.tol=1e-10`（仅有 solver 的模型支持）。重复 `--sweep` 进行笛卡尔积扫描；尺寸列表等数组参数可直接用 `--set sizes=[...]` 修改，或用数组的数组作为外层扫描值。

参数优先级：本模型默认 JSON → `--config` 文件 → `--set` → 每个 `--sweep` 点。未知参数、类型错误、非有限值与不支持的配置在计算前拒绝。自定义参数默认创建上海时区时间戳归档；也可显式指定 `--run-name YYYYMMDD_内容英文名`。探索不会替换教程默认索引。

## 参数表

扫描网格可用显式数组，或 `{"start":起点,"stop":终点,"num":点数,"scale":"linear或log","endpoint":true}`。可省略 scale、endpoint，分别默认为 linear、true。数值列表也可用范围对象；整数列表的网格必须生成整数。字符串、坐标矩阵等保持数组。

| 参数 | 默认值 | 含义 |
| --- | --- | --- |
| `J` | `1.0` | 交换/键耦合的能量尺度；本教程取 kB=1 |
| `pair_radius` | `24` | 二维相位构型的坐标范围 [-radius,radius] |
| `positions` | `[[-8.5,0.5],[8.5,0.5]]` | 各涡旋核心的 [x,y] 坐标，不得落在采样格点 |
| `charges` | `[1,-1]` | 各核心的整数绕行数，数量须匹配 positions |
| `phase_offset` | `0.0` | 整体相位偏移，弧度 |
| `quiver_stride` | `3` | 自旋箭头的绘图抽样步长 |
| `sizes` | `[16,24,32,48,64,96,128]` | 需要比较的系统尺寸列表 |
| `single_charge` | `1` | 单涡旋能量标度的整数绕行数 |
| `single_offset` | `[0.0,0.0]` | 单涡旋核心相对方格中心的 [x,y] 位移 |
| `fit_last_points` | `4` | 拟合 E 对 ln L 时使用最后多少个尺寸 |

## 物理约定与限制

固定为开放方格上的指定构型，不是热平衡 MC。charges 是整数；核心不得与采样点重合。大绕行数或密集核心可能在离散绕行图中分裂为多个缺陷，报告实际检测结果，不预设恰好两个涡旋。

图轴按标签归一化，CSV 与配置保留实际模型数值。改变参数可能改变适用的物理解释；脚本只执行已实现的模型与计算协议。

## 结果与复现

每次保存 `effective_config.json`、`run_manifest.json`、`data/`、`figures/` 和汇总指标。外层扫描的每个点在 `points/point_0000/` 等独立目录；总表为 `data/parameter_sweep_summary_metrics.csv`，完整索引为 `sweep_manifest.json`。一维、二维数值扫描轴还会生成参数依赖汇总图。

复现时把该次 `effective_config.json` 传回 `--config`，并给出新的归档名。固定随机种子可重现采样序列。模型的固定基准验证不代表任意新参数组已完成物理验收；项目另有 `npm run check:parameters` 检查 14 个模型的非默认配置、二维扫描与复现接口。

共用工具见 [common/README.md](../common/README.md)，全部命令见 [仿真总说明](../README.md)。
