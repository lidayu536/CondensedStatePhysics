# 端态的链长与空间包络：参数研究配置

[illustrated.json](illustrated.json) 是本模型独立教学研究的完整默认参数；[../study.py](../study.py) 负责计算与独立验证。所有扫描范围、尺寸、种子与精度选项集中在此配置中，默认模型 `../config.json` 不参与该协议。

| 参数 | 含义 |
| --- | --- |
| `t2` | 胞间跃迁能量尺度 |
| `ratios`、`cells` | t1/t2 与晶胞数的交叉扫描 |
| `density_cells`、`density_ratio` | 下方密度图的晶胞数与键比 |
| `density_states` | 固定为 2，平均完整的近零端态子空间 |
| `resolution_floor` | 相对 t2 的最低可分辨能级；未分辨点不用于指数参考 |
| `check_tolerance` | 独立奇异值谱和归一化检查容差 |

开放链，t1/t2 位于 (0,1)，尺寸限制为 2–128 晶胞。有限尺寸端态劈裂不等于无限链体隙。`resolution_floor` 以下的数据保留在 CSV，并在图中标记；r^N 同色虚线只给渐近斜率，不是拟合。密度曲线比较有限矩阵与几何包络，有限链修正写入验证。

运行入口从仓库根目录调用：

```powershell
python simulations/studies.py --model ssh --config path/to/partial.json --run-name 20261208_custom_parameter_study
python simulations/studies.py --model ssh --validate-only
```

`--config` 只需写待改参数；范围字段可以写数值数组，或 `{"start":0,"stop":2,"num":25}`。数值列表参数也可以用范围对象，整数列表必须产生整数。协议定义（如二聚体粒子数或周期边界）可能被限制，参数化不表示任意值均有相同物理解释。

结果按模型保存在 `../results/<run-name>/`，每个目录有有效配置、运行清单、独立验证、CSV 与 PNG/SVG。重放时引用已有 `effective_config.json` 并使用新名字；入口拒绝覆盖已有归档。新运行会更新独立 [../../study_catalog.json](../../study_catalog.json) 的本模型入口；网页构建仅读该索引。
