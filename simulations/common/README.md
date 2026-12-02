# 共用仿真工具

仅放多个模型都需要的算法与输出约定；Hamiltonian、专属参数和图像属于各模型目录。

| 文件 | 用途 |
| --- | --- |
| `configuration.py` | 严格 JSON、配置合并、覆盖、范围网格与可读摘要 |
| `registry.py` | 自动发现含 model.py 的模型目录，检查目录完整性，读取 CASE |
| `output.py` | 无头 Matplotlib、统一配色、CSV 与 PNG/SVG |
| `numerics.py` | 小矩阵和稀疏矩阵低能求解，固定初始向量 |
| `operators.py` | Pauli 矩阵与一般两带本征态 |
| `lattice.py` | 开放/周期键、固定粒子数基底、费米符号 |
| `honeycomb.py` | graphene/Haldane 共用的蜂窝几何和胞规范 |
| `topology.py` | 重叠链变量与 Chern 数，A=i⟨u∣∇u⟩ |
| `statistics.py` | 分块 jackknife 与自相关估计 |
| `validation.py` | 数值容差与小矩阵基态 |

修改共用算法后运行全量 `python simulations/validate.py`；修改输出逻辑时重跑受影响模型、重建网页。参见 [仿真总说明](../README.md)。

参数入口按 config.json → 用户 JSON → --set → --sweep 合并。逐模型 validate_config 负责物理及维度约束；通用类型检查拒绝未知字段。更改配置逻辑后运行 npm run check:parameters。
