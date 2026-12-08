# 横场扫描中的两类能隙：参数研究配置

[illustrated.json](illustrated.json) 是本模型独立教学研究的完整默认参数；[../study.py](../study.py) 负责计算与独立验证。所有扫描范围、尺寸、种子与精度选项集中在此配置中，默认模型 `../config.json` 不参与该协议。

| 参数 | 含义 |
| --- | --- |
| `J` | Pauli 自旋模型交换能量尺度 |
| `sizes` | 偶数自旋数，4–10 |
| `g_values` | 横场 g=h/J 网格 |
| `periodic` | 本研究固定 true，以便使用反周期 JW 独立基准 |
| `check_tolerance` | 自旋 ED 与 JW 能量和的容差 |

直接构建 2^L 维自旋矩阵并完整对角化；默认 L=6,8。图中有限最低两态差 E1−E0 与无限链准粒子体隙 2J|1−g| 分开。特别在有序区，前者可主要反映宇称双态隧穿，不能用它替代后者。仅两个小尺寸不用于拟合临界指数。

运行入口从仓库根目录调用：

```powershell
python simulations/studies.py --model tfim --config path/to/partial.json --run-name 20261208_custom_parameter_study
python simulations/studies.py --model tfim --validate-only
```

`--config` 只需写待改参数；范围字段可以写数值数组，或 `{"start":0,"stop":2,"num":25}`。数值列表参数也可以用范围对象，整数列表必须产生整数。协议定义（如二聚体粒子数或周期边界）可能被限制，参数化不表示任意值均有相同物理解释。

结果按模型保存在 `../results/<run-name>/`，每个目录有有效配置、运行清单、独立验证、CSV 与 PNG/SVG。重放时引用已有 `effective_config.json` 并使用新名字；入口拒绝覆盖已有归档。新运行会更新独立 [../../study_catalog.json](../../study_catalog.json) 的本模型入口；网页构建仅读该索引。
