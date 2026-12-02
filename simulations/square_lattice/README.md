# 二维方格：费米面与 van Hove 峰

本目录集中管理模型定义、计算、验证与输出。教程对应 [第 31 章](../../chapters/31-square-lattice.html)。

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
python simulations/run.py --model square_lattice
python simulations/validate.py --model square_lattice
```

原有命令 `python simulations/run.py --case square_lattice` 仍可使用。默认更新当前教学归档；改参数后若要保存另一轮结果：

```powershell
python simulations/run.py --model square_lattice --run-name 20261202_parameter_scan
```

新结果放在本目录的 `results/20261202_parameter_scan/`，保留运行清单，教程继续引用默认归档。验证脚本检查模型实现的解析基准，不自动为任意新参数扫描作物理验收。

## 方法、参数与读图

- 方法：均匀二维 k 网格能带、等能线与归一化直方图态密度。
- 教学参数：t=1；k 网格 512×512；每胞一个无自旋轨道；比较 t′=0 与 0.3；DOS 分箱宽约 0.04。
- 读图：左图颜色表示能量，不同等能线对应不同化学势；右图展示鞍点附近 DOS 峰，次近邻跃迁使峰偏离零能。
- 计算限制：DOS 峰高依赖网格和分箱，有限图中不是数学无穷；加自旋只改变计数，不改变这个色散形状。

- [square_lattice_fermi_contours_density_of_states.png](results/20261202_classic_lattice_models/figures/square_lattice_fermi_contours_density_of_states.png)

## 维护

修改本模型首先编辑本目录 `model.py` 与 `run.py`，同步更新本 README 和 `CASE` 的参数、限制。独立检查位于 `validate.py` 的 `validate()` 函数。共用算法见 [common/](../common/README.md)，新增模型步骤见 [上级 README](../README.md#新增模型)。

运行后执行 `npm run build` 和 `npm run check`，更新网页、图像及搜索索引。`catalog.json` 与运行清单由统一入口生成。
