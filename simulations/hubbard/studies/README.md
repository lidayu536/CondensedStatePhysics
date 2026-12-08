# 二聚体交换与真实双占据：参数研究配置

[illustrated.json](illustrated.json) 是本模型独立教学研究的完整默认参数；[../study.py](../study.py) 负责计算与独立验证。所有扫描范围、尺寸、种子与精度选项集中在此配置中，默认模型 `../config.json` 不参与该协议。

| 参数 | 含义 |
| --- | --- |
| `t` | 跃迁能量尺度 |
| `sites`、`particles` | 本精确二聚体协议固定为 L=N=2 |
| `u_over_t` | 排斥 U/t 的递增扫描网格 |
| `strong_coupling_min` | 只在超过此 U/t 时绘制 4t²/U 近似 |
| `check_tolerance` | 精确基态能、交换劈裂与双占据容差 |
| `finite_difference_tolerance` | 能量有限差分与双占据的交叉容差 |

三个自旋投影扇区合起来保留 N=2 的完整六维 Fock 空间。交换取数值全极化三重态能量减去数值基态能量；双占据是两点的总和。独立基准为 E0=(U−sqrt(U²+16t²))/2、Jeff=−E0、D=(1−U/sqrt(U²+16t²))/2。有限差分检查要求 U 网格足够密；任意粗网格可能主动报错，不能仅放宽容差掩盖问题。

运行入口从仓库根目录调用：

```powershell
python simulations/studies.py --model hubbard --config path/to/partial.json --run-name 20261208_custom_parameter_study
python simulations/studies.py --model hubbard --validate-only
```

`--config` 只需写待改参数；范围字段可以写数值数组，或 `{"start":0,"stop":2,"num":25}`。数值列表参数也可以用范围对象，整数列表必须产生整数。协议定义（如二聚体粒子数或周期边界）可能被限制，参数化不表示任意值均有相同物理解释。

结果按模型保存在 `../results/<run-name>/`，每个目录有有效配置、运行清单、独立验证、CSV 与 PNG/SVG。重放时引用已有 `effective_config.json` 并使用新名字；入口拒绝覆盖已有归档。新运行会更新独立 [../../study_catalog.json](../../study_catalog.json) 的本模型入口；网页构建仅读该索引。
