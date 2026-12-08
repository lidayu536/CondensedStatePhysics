# 子格质量与 Dirac 谷附近能带：参数研究配置

[illustrated.json](illustrated.json) 是本模型独立教学研究的完整默认参数；[../study.py](../study.py) 负责计算与独立验证。所有扫描范围、尺寸、种子与精度选项集中在此配置中，默认模型 `../config.json` 不参与该协议。

| 参数 | 含义 |
| --- | --- |
| `t`、`bond_length` | 跃迁能量与碳键长度尺度 |
| `masses_over_t` | 上方能带切线比较的 M/t 列表 |
| `q_values`、`q_direction` | 无量纲 q a_CC 网格与二维切线方向（自动归一化） |
| `mass_scan_over_t` | 下方 K 点直接隙的质量扫描 |
| `dirac_validation_q` | 独立小 q 斜率检查的动量偏移 |
| `check_tolerance`、`slope_tolerance` | 结构因子能量和 Dirac 斜率检查容差 |

最近邻等向跃迁，逐 k 构建 2×2 子格矩阵，再与独立结构因子表达式比较。波矢先除以实际键长，横轴采用 q a_CC，因此改变键长仍有明确单位。K 点直接隙为 2|M|，普通能谱丢失 M 的符号；两个谷的拓扑贡献不能由单谷能带切线确定。小 q 无质量斜率趋向 3/2。

运行入口从仓库根目录调用：

```powershell
python simulations/studies.py --model graphene --config path/to/partial.json --run-name 20261208_custom_parameter_study
python simulations/studies.py --model graphene --validate-only
```

`--config` 只需写待改参数；范围字段可以写数值数组，或 `{"start":0,"stop":2,"num":25}`。数值列表参数也可以用范围对象，整数列表必须产生整数。协议定义（如二聚体粒子数或周期边界）可能被限制，参数化不表示任意值均有相同物理解释。

结果按模型保存在 `../results/<run-name>/`，每个目录有有效配置、运行清单、独立验证、CSV 与 PNG/SVG。重放时引用已有 `effective_config.json` 并使用新名字；入口拒绝覆盖已有归档。新运行会更新独立 [../../study_catalog.json](../../study_catalog.json) 的本模型入口；网页构建仅读该索引。
