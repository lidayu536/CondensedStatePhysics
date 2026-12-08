# 端态的链长与空间包络：实际教学运行

上海日期：2026-12-08。完整默认参数见 [effective_config.json](effective_config.json)，计算和软件版本见 [run_manifest.json](run_manifest.json)，独立物理核对见 [validation.json](validation.json)。

- [figures/](figures/)：同名 PNG 和 SVG，可用于网页阅读及矢量导出。
- [data/](data/)：逐图原始或汇总 CSV，列名明确能量和无量纲比值。
- [../../study.py](../../study.py)：研究实现，复用同模型 `model.py`。
- [../../studies/README.md](../../studies/README.md)：参数意义、限制与重放命令。

开放链，t1/t2 位于 (0,1)，尺寸限制为 2–128 晶胞。有限尺寸端态劈裂不等于无限链体隙。`resolution_floor` 以下的数据保留在 CSV，并在图中标记；r^N 同色虚线只给渐近斜率，不是拟合。密度曲线比较有限矩阵与几何包络，有限链修正写入验证。

请在仓库根目录用 `python simulations/studies.py --model ssh --validate-only` 重新检查。复现使用本目录有效配置和新 `--run-name`，不覆盖本归档。网页静态构建不会执行本研究。
