# 目录与维护指南

## 按工作找到文件

| 工作 | 位置与说明 |
| --- | --- |
| 阅读教程 | 根目录 index.html、models.html、explore.html、book.html；[项目说明](../README.md) |
| 修改章节、习题、引用 | [course/README.md](../course/README.md) |
| 修改逐题详解、选项分析 | [assessments/README.md](../course/assessments/README.md) |
| 新增计算与条件辨析选择题 | [choices/README.md](../course/assessments/choices/README.md) |
| 调整选择题题组排版 | [assets/assessments/README.md](../assets/assessments/README.md) |
| 修改公式推导、依据与绑定 | [derivations/README.md](../course/derivations/README.md) |
| 修改引用处重列的主要公式 | [recall.py](../course/derivations/recall.py) 与 [reuse.py](../course/derivations/reuse.py)；规范见推导目录 README |
| 补充符号、运算中间行与易错点 | [details/README.md](../course/derivations/details/README.md) |
| 修改逐步阅读与推导卡片 | [derivations/README.md](../assets/derivations/README.md) |
| 修改章节交互图解 | [teaching/README.md](../assets/teaching/README.md) |
| 绘制结构、边界和过程示意 | [visuals/README.md](../course/visuals/README.md)；输出在 [illustrations/README.md](../assets/illustrations/README.md) |
| 优先选用参考教材原图 | [references/README.md](../assets/references/README.md)；逐来源保留章节/图号、许可、资源 URL、裁切与 SHA-256 |
| 修改正文图像卡片与辅助提示 | [visuals/README.md](../assets/visuals/README.md) |
| 扩充实际计算的参数依赖图 | [simulations/README.md](../simulations/README.md) 的参数图研究，各模型 study.py / studies/ |
| 查看生成的章节 | [chapters/README.md](../chapters/README.md) |
| 调整样式或交互 | [assets/README.md](../assets/README.md) |
| 修改构建与检查 | [tools/README.md](../tools/README.md) |
| 修改或新增具体模型 | [simulations/README.md](../simulations/README.md) |
| 修改共用计算算法 | [common/README.md](../simulations/common/README.md) |
| 查看截图、临时诊断 | [test-results/README.md](../test-results/README.md) |

## 文件归属

- 源码：课程、样式、交互函数、模型定义、绘图与验证。优先修改源码。
- 可阅读生成物：HTML、搜索索引、默认仿真结果、运行清单、索引与科学验证报告。随 Git 保存。
- `visual-index.json`：构建时生成的 36 幅示意图的章节、小节、推导入口及六项参数研究的图像/数据/有效配置清单。来源分别为 course/visuals/ 与 simulations/study_catalog.json，不手改清单。
- 同一图像清单还记录 11 幅教材图、两本来源与基础章节的七个可选自绘补充框；教材数据来自 assets/references/catalog.json 及每书 manifest。增加教材只需独立来源目录并登记 catalog；不要把某一书名或图数写死进页面模板。
- `formula-origins.json`：构建时生成的正文小节/算例、展示公式和推导锚点清单，不手工修改。`inline[].units[]` 的 `mode` 区分完整推导（`full`）与当地引用（`reference`）；前者的 `inputs` 记录前文结论、必填公式与条件，后者的 `target/application/recall` 记录首次证明、当地运用与重列公式。自测详解及中间推演在各自单元内解释，不递归重复登记。它记录来源路径，不声称机器验证了全部科学论证。
- 同一清单的 `detailed_units/calculation_lines/reading_guides` 汇总细算单元、中间行与符号说明数量，浏览器检查据此核对整本覆盖。步骤目标使用原有推导锚点加 `-step-序号`，章内、整本和离线均可导航。
- 缓存：node_modules/、__pycache__/、.venv/，由 Git 忽略。
- 截图和临时诊断：集中放在 test-results/，只保留目录 README 到 Git。

根目录保留阅读入口、项目级配置与总 README。新增功能放在所属目录；新子系统附 README。正式图像、数据和模型专用代码不跨目录复制。

## 修改后的验证

| 范围 | 操作 |
| --- | --- |
| 正文、引用 | npm run build → npm run check |
| 推导内容或公式 | 同步 course/derivations 的步骤、绑定与 reuse.py 的输入/当地应用 → 构建及快速检查；排版/逐步阅读变化再做浏览器检查 |
| 参数探究任务与教程命令 | npm run build → npm run check:explorations；页面变化再做浏览器检查 |
| 单个模型 | 运行与验证该模型 → 重建与快速检查 |
| 正文示意图 | 修改 course/visuals → npm run build 与 npm run check；检查 SVG 标签边界、手机局部横移与打印 |
| 新增参数图研究 | 运行 simulations/studies.py 的对应模型 → npm run check:studies → 构建、快速与浏览器检查；审阅实际导出图 |
| 参数配置、扫描接口 | npm run check:parameters；检查实际配置快照与独立归档 |
| 共用算法、输出 | 全量科学验证，重跑受影响模型，再重建与快速检查 |
| 布局、导航、交互 | 快速检查，再运行 npm run test:browser |

探索性扫描用新日期与内容归档名，放在所属模型内。保留参数、种子、软件版本和清单。目录迁移要同步链接、导入、命令、README。

提交前检查 git diff 与 git diff --check，将源码与对应可阅读生成物一起提交。当前未配置远程仓库，提交只在本机。

模型默认参数只维护在各自 config.json；探索配置放在所属模型 configs/，结果留在 results/。修改模型配置契约时同步模型 README，并提供 validate_config 与非默认检查。
