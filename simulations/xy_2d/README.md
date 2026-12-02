# 二维 XY：涡旋对与对数能量

本目录集中管理模型定义、计算、验证与输出。教程对应 [第 34 章](../../chapters/34-xy-bkt.html)。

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
python simulations/run.py --model xy_2d
python simulations/validate.py --model xy_2d
```

原有命令 `python simulations/run.py --case xy_vortices` 仍可使用。默认更新当前教学归档；改参数后若要保存另一轮结果：

```powershell
python simulations/run.py --model xy_2d --run-name 20261202_parameter_scan
```

新结果放在本目录的 `results/20261202_parameter_scan/`，保留运行清单，教程继续引用默认归档。验证脚本检查模型实现的解析基准，不自动为任意新参数扫描作物理验收。

## 方法、参数与读图

- 方法：显式离散相位构型、键能求和和闭合回路绕行数。
- 教学参数：J=1；开放边界；涡旋对放在半整数坐标；单涡旋 L=16…128。
- 读图：左图箭头是自旋方向，圆圈标出由相位绕行算出的正负涡旋；右图对比能量与 lnL 的近线性关系。
- 计算限制：这是指定构型的能量计算，不是热平衡 Monte Carlo；它解释 BKT 的能熵竞争，不从这些静态图确定 TBKT。

- [xy_vortex_pair_logarithmic_energy.png](results/20261202_classic_lattice_models/figures/xy_vortex_pair_logarithmic_energy.png)

## 维护

修改本模型首先编辑本目录 `model.py` 与 `run.py`，同步更新本 README 和 `CASE` 的参数、限制。独立检查位于 `validate.py` 的 `validate()` 函数。共用算法见 [common/](../common/README.md)，新增模型步骤见 [上级 README](../README.md#新增模型)。

运行后执行 `npm run build` 和 `npm run check`，更新网页、图像及搜索索引。`catalog.json` 与运行清单由统一入口生成。
