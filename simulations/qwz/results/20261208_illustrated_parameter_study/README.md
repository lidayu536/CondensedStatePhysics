# 质量扫描、离散曲率与网格检查：实际教学运行

上海日期：2026-12-08。完整默认参数见 [effective_config.json](effective_config.json)，计算和软件版本见 [run_manifest.json](run_manifest.json)，独立物理核对见 [validation.json](validation.json)。

- [figures/](figures/)：同名 PNG 和 SVG，可用于网页阅读及矢量导出。
- [data/](data/)：逐图原始或汇总 CSV，列名明确能量和无量纲比值。
- [../../study.py](../../study.py)：研究实现，复用同模型 `model.py`。
- [../../studies/README.md](../../studies/README.md)：参数意义、限制与重放命令。

已有下能带约定为 C(m/t=−1)=+1、C(+1)=−1；m/t=−2,0,2 闭隙处不定义 C，CSV 该列留空。曲率热图显示每个小方格 FHS 通量除以面积，积分为 C。独立四 Dirac 质量相图、连续曲率积分与随机规范相位分别检验符号和数值方法；多网格给出稳定性证据，整数本身不能证明任意粗网格均已收敛。

请在仓库根目录用 `python simulations/studies.py --model qwz --validate-only` 重新检查。复现使用本目录有效配置和新 `--run-name`，不覆盖本归档。网页静态构建不会执行本研究。
