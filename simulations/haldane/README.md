# Haldane：谷质量与拓扑相图

本目录集中管理模型定义、计算、验证与输出。教程对应 [第 35 章](../../chapters/35-chern-models.html)。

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
python simulations/run.py --model haldane
python simulations/validate.py --model haldane
```

原有命令 `python simulations/run.py --case haldane_chern` 仍可使用。默认更新当前教学归档；改参数后若要保存另一轮结果：

```powershell
python simulations/run.py --model haldane --run-name 20261202_parameter_scan
```

新结果放在本目录的 `results/20261202_parameter_scan/`，保留运行清单，教程继续引用默认归档。验证脚本检查模型实现的解析基准，不自动为任意新参数扫描作物理验收。

## 方法、参数与读图

- 方法：蜂窝周期胞规范的 2×2 Bloch 本征态；数值链变量 Chern 与谷质量相界比较。
- 教学参数：t1=1、t2=0.15；φ=π/2 时扫描子格势 M；C 网格 39 与 63，均为 3 的倍数以包含 K 点。
- 读图：左图是谷质量给出的相图，标记是独立本征态计算；右图比较质量变号、直接隙闭合与数值 Chern 的改变。
- 计算限制：相图颜色来自解析谷质量判据，标记和右图离散点才是数值 Chern；d0 在 φ=π/2 为零，符号由本教程明确的次近邻方向与 Berry 约定固定。

- [haldane_valley_mass_chern_phase_diagram.png](results/20261202_classic_lattice_models/figures/haldane_valley_mass_chern_phase_diagram.png)

## 维护

修改本模型首先编辑本目录 `model.py` 与 `run.py`，同步更新本 README 和 `CASE` 的参数、限制。独立检查位于 `validate.py` 的 `validate()` 函数。共用算法见 [common/](../common/README.md)，新增模型步骤见 [上级 README](../README.md#新增模型)。

运行后执行 `npm run build` 和 `npm run check`，更新网页、图像及搜索索引。`catalog.json` 与运行清单由统一入口生成。
