# 二聚体交换与真实双占据：实际教学运行

上海日期：2026-12-08。完整默认参数见 [effective_config.json](effective_config.json)，计算和软件版本见 [run_manifest.json](run_manifest.json)，独立物理核对见 [validation.json](validation.json)。

- [figures/](figures/)：同名 PNG 和 SVG，可用于网页阅读及矢量导出。
- [data/](data/)：逐图原始或汇总 CSV，列名明确能量和无量纲比值。
- [../../study.py](../../study.py)：研究实现，复用同模型 `model.py`。
- [../../studies/README.md](../../studies/README.md)：参数意义、限制与重放命令。

三个自旋投影扇区合起来保留 N=2 的完整六维 Fock 空间。交换取数值全极化三重态能量减去数值基态能量；双占据是两点的总和。独立基准为 E0=(U−sqrt(U²+16t²))/2、Jeff=−E0、D=(1−U/sqrt(U²+16t²))/2。有限差分检查要求 U 网格足够密；任意粗网格可能主动报错，不能仅放宽容差掩盖问题。

请在仓库根目录用 `python simulations/studies.py --model hubbard --validate-only` 重新检查。复现使用本目录有效配置和新 `--run-name`，不覆盖本归档。网页静态构建不会执行本研究。
