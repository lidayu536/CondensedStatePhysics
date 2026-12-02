# Anderson 链：随机波函数与 IPR

本目录集中管理模型定义、计算、验证与输出。教程对应 [第 19 章](../../chapters/19-disorder.html)。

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
python simulations/run.py --model anderson_1d
python simulations/validate.py --model anderson_1d
```

原有命令 `python simulations/run.py --case anderson_1d` 仍可使用。默认更新当前教学归档；改参数后若要保存另一轮结果：

```powershell
python simulations/run.py --model anderson_1d --run-name 20261202_parameter_scan
```

新结果放在本目录的 `results/20261202_parameter_scan/`，保留运行清单，教程继续引用默认归档。验证脚本检查模型实现的解析基准，不自动为任意新参数扫描作物理验收。

## 方法、参数与读图

- 方法：三对角本征求解；32 个独立无序样本并比较三个尺寸。
- 教学参数：t=1；开链 L=64,128,256；W=0,0.5,1,2,4,6；wj 均匀分布于 [−W/2,W/2]；种子 41000+1000L+100W+sample。
- 读图：左图是单个样本带中心附近态的对数概率；右图是带中心附近 8 个态的平均 IPR，再对样本平均。误差条为样本均值标准误。
- 计算限制：有限尺寸和有限样本仅展示局域化趋势，不从这张图拟合普遍临界点或声称发现一维金属相。左图概率在 10⁻¹⁶ 处设置显示下限，CSV 中保留未裁剪数值。

- [anderson_wavefunctions_ipr_size_scaling.png](results/20261202_classic_lattice_models/figures/anderson_wavefunctions_ipr_size_scaling.png)

## 维护

修改本模型首先编辑本目录 `model.py` 与 `run.py`，同步更新本 README 和 `CASE` 的参数、限制。独立检查位于 `validate.py` 的 `validate()` 函数。共用算法见 [common/](../common/README.md)，新增模型步骤见 [上级 README](../README.md#新增模型)。

运行后执行 `npm run build` 和 `npm run check`，更新网页、图像及搜索索引。`catalog.json` 与运行清单由统一入口生成。
