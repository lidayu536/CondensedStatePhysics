# 构建与检查工具

所有命令从仓库根目录运行；这里不保存正文或数值输出。

| 文件 | 入口 | 作用 |
| --- | --- | --- |
| `build.py` | npm run build 第一步 | 从 course/ 与仿真索引生成 HTML、搜索索引 |
| `assessments.py` | build.py 调用 | 合并概念/计算/辨析题，呈现独立答题表单、逐项解析与共用图解入口，保留原题锚点 |
| `visuals.py` | build.py 调用 | 在已安排推导的正文里插入示意图和归档参数图，同步章节、整本、图像目录与 visual-index.json |
| `import_reference_figures.py` | 手工独立执行 | 从已固定来源导入教材图片、校验源摘要，执行清单中的裁切并存为本地 PNG；需要 Pillow，常规构建不联网 |
| `reference_assets.py` | 构建、导入与检查共用 | 从教材 catalog 和每书 manifest 加载图、许可与基础章节优先规则，支持后续新增教材目录 |
| `render-teaching.cjs` | npm run build 第二步 | 将章节图解默认 SVG、控件和读数写入 HTML，供离线及无脚本阅读 |
| `render-math.cjs` | npm run build 第三步 | 严格排版公式，复制本地 KaTeX 样式和字体 |
| `check.py` | npm run check 第一步 | 检查页面、链接/锚点、公式、章节与模型组织 |
| `derivations.py` | build.py 调用 | 就地呈现推导/引用、目标/符号与细算，按句分段并生成步骤路线、稳定锚点和来源清单 |
| `check_derivations.py` | npm run check 第二步 | 全节/算例绑定、前文顺序/无环、每个引用处的 KaTeX 原式与作者选式逐项一致、细算说明、步骤锚点与整本覆盖；独立积分及算符矩阵核对 |
| `check_visuals.py` | npm run check 第三步 | 示意图语义、无外链资源、所属小节与推导、参数图的有效配置/数据/清单/验证记录、整本同步 |
| `model-check.cjs` | npm run check 第四步 | 六个交互模型的解析极限和数值关系 |
| `check_explorations.py` | npm run check:explorations | 验证教程内全部命令的每个配置点，并核对 SSH 算例归档 |
| `teaching-check.cjs` | npm run check 第五步 | 检查 36 组章节模型的控制范围和重要物理关系 |
| `browser-check.cjs` | npm run test:browser | 桌面/手机、全部选择题选项反馈、单题重做隔离、键盘、打印及断网检查，截图进 test-results/ |
| `derivation-browser-check.cjs` | npm run test:browser 后半段 | 正文位置、引用处不跳页即见原式、回跳、细算/符号、步骤路线与逐步状态、手机长式、整本内链/打印及无脚本离线阅读 |
| `visual-browser-check.cjs` | npm run test:browser 最后一步 | 全部 SVG 文字边界、提示开关、移动端局部横移、仿真图读取、数据入口、整本、打印及离线无脚本读图 |

构建需要 Python 3.9+、Node.js 22+ 和 `npm ci`，无需科学计算依赖。模型运行环境另见 [simulations/README.md](../simulations/README.md)。

浏览器检查先另开终端启动 `npm run serve`，再执行 `npm run test:browser`。默认端口 8000；BASE_URL 和 BROWSER_CHANNEL 可覆盖地址、浏览器。检查后停止自己启动的服务。

模型由 registry 自动发现；网页构建只读已生成索引，不重算仿真。流程见 [维护指南](../docs/README.md)。

参数接口的端到端检查位于 [simulations/check_parameters.py](../simulations/check_parameters.py)，命令为 npm run check:parameters。它试跑全部非默认小系统和扫描，不改教学索引。
