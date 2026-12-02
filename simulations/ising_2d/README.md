# 二维 Ising：真正运行 Monte Carlo

本目录集中管理模型定义、计算、验证与输出。教程对应 [第 33 章](../../chapters/33-ising-monte-carlo.html)。

## 文件与修改位置

| 路径 | 用途 |
| --- | --- |
| [model.py](model.py) | Hamiltonian、模型几何或可观测量定义 |
| [run.py](run.py) | `CASE` 元数据、参数扫描、绘图与数据导出 |
| [validate.py](validate.py) | 独立解析极限、对称性或小系统检查 |
| [results/20261202_classic_lattice_models/](results/20261202_classic_lattice_models/run_manifest.json) | 本次教学运行的参数、软件版本与输出清单 |
| `results/20261202_classic_lattice_models/figures/` | PNG 与同名 SVG |
| `results/20261202_classic_lattice_models/data/` | 原始 CSV 表 |
| `results/20261202_classic_lattice_models/validation.json` | 本模型已运行的验证结果 |

## 运行与验证

从仓库根目录运行，科学计算依赖见 [统一环境说明](../README.md)：

```powershell
python simulations/run.py --model ising_2d
python simulations/validate.py --model ising_2d
```

原有命令 `python simulations/run.py --case ising_2d_mc` 仍可使用。默认更新当前教学归档；改参数后若要保存另一轮结果：

```powershell
python simulations/run.py --model ising_2d --run-name 20261202_parameter_scan
```

新结果放在本目录的 `results/20261202_parameter_scan/`，保留运行清单，教程继续引用默认归档。验证脚本检查模型实现的解析基准，不自动为任意新参数扫描作物理验收。

## 方法、参数与读图

- 方法：周期偶数方格的棋盘 Metropolis；三条独立链；分块 jackknife 与链间误差比较。
- 教学参数：J=kB=1；L=12,24；10 个温度；每链热化 800 sweep，再测量 1600 sweep、每 4 sweep 记录；分块 20 个记录；3 个固定种子。
- 读图：磁化绝对值在临界区随尺寸平滑变化，比热出现有限峰；构型图展示低温磁畴、中间临界纹理与高温无序。
- 计算限制：有限网格无真正非解析相变；误差条是有限采样估计，临界慢化可能使其偏小，不能用两种尺寸和短链精确拟合 Tc 或临界指数。

- [ising_2d_magnetization_heat_capacity.png](results/20261202_classic_lattice_models/figures/ising_2d_magnetization_heat_capacity.png)
- [ising_2d_spin_snapshots_temperature.png](results/20261202_classic_lattice_models/figures/ising_2d_spin_snapshots_temperature.png)

## 维护

修改本模型首先编辑本目录 `model.py` 与 `run.py`，同步更新本 README 和 `CASE` 的参数、限制。独立检查位于 `validate.py` 的 `validate()` 函数。共用算法见 [common/](../common/README.md)，新增模型步骤见 [上级 README](../README.md#新增模型)。

运行后执行 `npm run build` 和 `npm run check`，更新网页、图像及搜索索引。`catalog.json` 与运行清单由统一入口生成。
