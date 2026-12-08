# 横场扫描中的两类能隙：实际教学运行

上海日期：2026-12-08。完整默认参数见 [effective_config.json](effective_config.json)，计算和软件版本见 [run_manifest.json](run_manifest.json)，独立物理核对见 [validation.json](validation.json)。

- [figures/](figures/)：同名 PNG 和 SVG，可用于网页阅读及矢量导出。
- [data/](data/)：逐图原始或汇总 CSV，列名明确能量和无量纲比值。
- [../../study.py](../../study.py)：研究实现，复用同模型 `model.py`。
- [../../studies/README.md](../../studies/README.md)：参数意义、限制与重放命令。

直接构建 2^L 维自旋矩阵并完整对角化；默认 L=6,8。图中有限最低两态差 E1−E0 与无限链准粒子体隙 2J|1−g| 分开。特别在有序区，前者可主要反映宇称双态隧穿，不能用它替代后者。仅两个小尺寸不用于拟合临界指数。

请在仓库根目录用 `python simulations/studies.py --model tfim --validate-only` 重新检查。复现使用本目录有效配置和新 `--run-name`，不覆盖本归档。网页静态构建不会执行本研究。
