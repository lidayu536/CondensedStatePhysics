# 质量扫描、离散曲率与网格检查：参数研究配置

[illustrated.json](illustrated.json) 是本模型独立教学研究的完整默认参数；[../study.py](../study.py) 负责计算与独立验证。所有扫描范围、尺寸、种子与精度选项集中在此配置中，默认模型 `../config.json` 不参与该协议。

| 参数 | 含义 |
| --- | --- |
| `t` | sin/cos 项的共同能量尺度 |
| `mass_over_t`、`grids` | m/t 与每方向 FHS 网格大小的交叉扫描 |
| `curvature_masses_over_t`、`curvature_grid` | 至少两个质量的曲率图及其网格 |
| `validation_grid` | 独立连续解析 Berry 曲率的积分网格 |
| `gauge_seed` | 随机局部本征态相位检验的种子 |
| `gap_tolerance` | 闭隙排除能量容差 |
| `check_tolerance`、`analytic_integral_tolerance` | FHS/规范不变性与连续积分容差 |

已有下能带约定为 C(m/t=−1)=+1、C(+1)=−1；m/t=−2,0,2 闭隙处不定义 C，CSV 该列留空。曲率热图显示每个小方格 FHS 通量除以面积，积分为 C。独立四 Dirac 质量相图、连续曲率积分与随机规范相位分别检验符号和数值方法；多网格给出稳定性证据，整数本身不能证明任意粗网格均已收敛。

运行入口从仓库根目录调用：

```powershell
python simulations/studies.py --model qwz --config path/to/partial.json --run-name 20261208_custom_parameter_study
python simulations/studies.py --model qwz --validate-only
```

`--config` 只需写待改参数；范围字段可以写数值数组，或 `{"start":0,"stop":2,"num":25}`。数值列表参数也可以用范围对象，整数列表必须产生整数。协议定义（如二聚体粒子数或周期边界）可能被限制，参数化不表示任意值均有相同物理解释。

结果按模型保存在 `../results/<run-name>/`，每个目录有有效配置、运行清单、独立验证、CSV 与 PNG/SVG。重放时引用已有 `effective_config.json` 并使用新名字；入口拒绝覆盖已有归档。新运行会更新独立 [../../study_catalog.json](../../study_catalog.json) 的本模型入口；网页构建仅读该索引。
