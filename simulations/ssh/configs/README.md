# SSH 参数探索配置

[finite_size.json](finite_size.json) 是部分配置，固定 t1/t2=0.6，其余参数继承模型默认 JSON。

从仓库根目录运行：

```powershell
python simulations/run.py --model ssh --config simulations/ssh/configs/finite_size.json --sweep cells=[8,12,16] --run-name 20261202_ssh_finite_size_scan
```

完整有效配置和每个尺寸的图/CSV 分别保存；汇总表比较最小绝对能量与端部权重。这里的最小绝对能量反映有限链端态混合导致的劈裂尺度。保持截断和耦合不变，仅改变长度。

已运行结果：[扫描清单](../results/20261202_ssh_finite_size_scan/sweep_manifest.json) · [参数依赖图](../results/20261202_ssh_finite_size_scan/figures/parameter_dependence_summary.png) · [汇总 CSV](../results/20261202_ssh_finite_size_scan/data/parameter_sweep_summary_metrics.csv)。

复现时换一个 run-name，已有探索归档不会被静默覆盖。其他探索配置也放在本目录，并在这里说明用途与覆盖哪些默认参数。
