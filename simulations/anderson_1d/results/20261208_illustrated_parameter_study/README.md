# 无序、有限尺寸与 IPR 的统计：实际教学运行

上海日期：2026-12-08。完整默认参数见 [effective_config.json](effective_config.json)，计算和软件版本见 [run_manifest.json](run_manifest.json)，独立物理核对见 [validation.json](validation.json)。

- [figures/](figures/)：同名 PNG 和 SVG，可用于网页阅读及矢量导出。
- [data/](data/)：逐图原始或汇总 CSV，列名明确能量和无量纲比值。
- [../../study.py](../../study.py)：研究实现，复用同模型 `model.py`。
- [../../studies/README.md](../../studies/README.md)：参数意义、限制与重放命令。

每个尺寸与样本编号生成独立基础无序，跨 W 共用同一基础图案；取第 L/2 个（零起编号）能级，位于带中心附近。误差条是样本标准误，不是所有样本的标准差。单个态不能替代统计平均；对数图下限形成的平台没有物理含义。默认 3 个尺寸、6 个无序、20 个样本，共 360 次三对角计算。

请在仓库根目录用 `python simulations/studies.py --model anderson_1d --validate-only` 重新检查。复现使用本目录有效配置和新 `--run-name`，不覆盖本归档。网页静态构建不会执行本研究。
