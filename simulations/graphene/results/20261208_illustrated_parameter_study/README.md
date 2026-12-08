# 子格质量与 Dirac 谷附近能带：实际教学运行

上海日期：2026-12-08。完整默认参数见 [effective_config.json](effective_config.json)，计算和软件版本见 [run_manifest.json](run_manifest.json)，独立物理核对见 [validation.json](validation.json)。

- [figures/](figures/)：同名 PNG 和 SVG，可用于网页阅读及矢量导出。
- [data/](data/)：逐图原始或汇总 CSV，列名明确能量和无量纲比值。
- [../../study.py](../../study.py)：研究实现，复用同模型 `model.py`。
- [../../studies/README.md](../../studies/README.md)：参数意义、限制与重放命令。

最近邻等向跃迁，逐 k 构建 2×2 子格矩阵，再与独立结构因子表达式比较。波矢先除以实际键长，横轴采用 q a_CC，因此改变键长仍有明确单位。K 点直接隙为 2|M|，普通能谱丢失 M 的符号；两个谷的拓扑贡献不能由单谷能带切线确定。小 q 无质量斜率趋向 3/2。

请在仓库根目录用 `python simulations/studies.py --model graphene --validate-only` 重新检查。复现使用本目录有效配置和新 `--run-name`，不覆盖本归档。网页静态构建不会执行本研究。
