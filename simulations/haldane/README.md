# Haldane：谷质量与拓扑相图

教程对应 [第 35 章](../../chapters/35-chern-models.html)。本目录独立管理模型、默认配置、计算、验证与结果。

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
python simulations/run.py --model haldane --print-config
python simulations/run.py --model haldane
python simulations/run.py --model haldane --sweep phi=[0.3,0.8,1.3]
python simulations/validate.py --model haldane
```

通过 `--config 路径.json` 加载部分或完整配置，`--set 参数=JSON值` 覆盖；嵌套参数写 `--set solver.tol=1e-10`（仅有 solver 的模型支持）。重复 `--sweep` 进行笛卡尔积扫描；尺寸列表等数组参数可直接用 `--set sizes=[...]` 修改，或用数组的数组作为外层扫描值。

参数优先级：本模型默认 JSON → `--config` 文件 → `--set` → 每个 `--sweep` 点。未知参数、类型错误、非有限值与不支持的配置在计算前拒绝。自定义参数默认创建上海时区时间戳归档；也可显式指定 `--run-name YYYYMMDD_内容英文名`。探索不会替换教程默认索引。

## 参数表

扫描网格可用显式数组，或 `{"start":起点,"stop":终点,"num":点数,"scale":"linear或log","endpoint":true}`。可省略 scale、endpoint，分别默认为 linear、true。数值列表也可用范围对象；整数列表的网格必须生成整数。字符串、坐标矩阵等保持数组。

| 参数 | 默认值 | 含义 |
| --- | --- | --- |
| `t1` | `1.0` | 蜂窝最近邻跃迁能量 |
| `t2` | `0.15` | SSH 胞间跃迁或 Haldane 次近邻跃迁能量，依本模型定义 |
| `phi` | `1.5707963267948966` | Haldane 质量扫描所用次近邻相位，弧度 |
| `phase_phi` | `{"start":-3.141592653589793,"stop":3.141592653589793,"num":241}` | 解析相图横轴相位网格 |
| `phase_mass` | `{"start":-1.4,"stop":1.4,"num":241}` | 解析相图纵轴质量网格 |
| `mass` | `{"start":-1.3,"stop":1.3,"num":53}` | Haldane 数值质量扫描网格 |
| `check_phis` | `[-1.5707963267948966,1.5707963267948966]` | 相图数值检查点的相位列表 |
| `check_masses` | `[-1.0,0.0,1.0]` | 相图数值检查点的子格质量列表 |
| `chern_meshes` | `[39,63]` | 独立计算 Chern 的二维网格大小列表；差异写入汇总指标 |
| `phase_data_stride` | `4` | 相图 CSV 每方向的抽样步长 |
| `gap_tolerance` | `1e-09` | 闭隙排除的能量容差；不在闭隙点硬报整数 |

## 物理约定与限制

t1>0；t2 和 phi 可扫描。不同于默认 phi=pi/2，其他相位的 d0 标量平移不改变本征态 Chern；本例报告谷直接隙，不保证半填充时的全局间接绝缘隙。闭隙点留空；建议 Chern 网格为 3 的倍数以包含谷点。

图轴按标签归一化，CSV 与配置保留实际模型数值。改变参数可能改变适用的物理解释；脚本只执行已实现的模型与计算协议。

## 结果与复现

每次保存 `effective_config.json`、`run_manifest.json`、`data/`、`figures/` 和汇总指标。外层扫描的每个点在 `points/point_0000/` 等独立目录；总表为 `data/parameter_sweep_summary_metrics.csv`，完整索引为 `sweep_manifest.json`。一维、二维数值扫描轴还会生成参数依赖汇总图。

复现时把该次 `effective_config.json` 传回 `--config`，并给出新的归档名。固定随机种子可重现采样序列。模型的固定基准验证不代表任意新参数组已完成物理验收；项目另有 `npm run check:parameters` 检查 14 个模型的非默认配置、二维扫描与复现接口。

共用工具见 [common/README.md](../common/README.md)，全部命令见 [仿真总说明](../README.md)。
