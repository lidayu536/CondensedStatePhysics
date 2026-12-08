# 无序、有限尺寸与 IPR 的统计：参数研究配置

[illustrated.json](illustrated.json) 是本模型独立教学研究的完整默认参数；[../study.py](../study.py) 负责计算与独立验证。所有扫描范围、尺寸、种子与精度选项集中在此配置中，默认模型 `../config.json` 不参与该协议。

| 参数 | 含义 |
| --- | --- |
| `t` | 跃迁能量尺度 |
| `sizes`、`disorder_over_t` | 偶数开放链长度与 W/t 的交叉扫描 |
| `samples`、`seed` | 每点独立样本数与固定随机种子 |
| `profile_size`、`profile_disorder_over_t`、`profile_sample` | 单个波函数图的尺寸、无序和样本编号 |
| `plot_density_floor` | 对数图的显示下限，不修改原始概率 |
| `check_tolerance` | 开放清洁链精确 IPR、归一化与统计汇总容差 |

每个尺寸与样本编号生成独立基础无序，跨 W 共用同一基础图案；取第 L/2 个（零起编号）能级，位于带中心附近。误差条是样本标准误，不是所有样本的标准差。单个态不能替代统计平均；对数图下限形成的平台没有物理含义。默认 3 个尺寸、6 个无序、20 个样本，共 360 次三对角计算。

运行入口从仓库根目录调用：

```powershell
python simulations/studies.py --model anderson_1d --config path/to/partial.json --run-name 20261208_custom_parameter_study
python simulations/studies.py --model anderson_1d --validate-only
```

`--config` 只需写待改参数；范围字段可以写数值数组，或 `{"start":0,"stop":2,"num":25}`。数值列表参数也可以用范围对象，整数列表必须产生整数。协议定义（如二聚体粒子数或周期边界）可能被限制，参数化不表示任意值均有相同物理解释。

结果按模型保存在 `../results/<run-name>/`，每个目录有有效配置、运行清单、独立验证、CSV 与 PNG/SVG。重放时引用已有 `effective_config.json` 并使用新名字；入口拒绝覆盖已有归档。新运行会更新独立 [../../study_catalog.json](../../study_catalog.json) 的本模型入口；网页构建仅读该索引。
