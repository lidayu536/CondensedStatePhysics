# 凝聚态物理理论入门

面向初学者的中文静态 HTML 教程。以晶体中的电子、离子和自旋为主线，从数学、量子、统计基础出发，连接声子、能带、输运、多体、有序态与现代主题。

## 开始阅读

直接双击根目录的 **index.html**。正文、公式、字体、搜索索引和交互模型均在本地，不依赖 CDN。外部参考讲义需要联网。

建议在本目录运行本地服务，再打开 [http://127.0.0.1:8000](http://127.0.0.1:8000)：

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

在终端按 `Ctrl+C` 停止。HTTP 模式下跨页面的本机进度存储更稳定；`file://` 模式下不同浏览器的存储行为可能不同。读取教程不需要安装 Node.js 或任何 Python 包。

## 教程包含什么

- **36 章**：概念解释、模型假设、关键推导、算例、常见误区、章节总结与延伸阅读。
- **119 个推导单元、371 个步骤**：折叠卡片直接放在对应正文公式组或结论之后，说明新式子的定义、假设、前文输入与当前运算，支持逐步推演。76 条前文输入与 90 处重复使用都在本处重列所用主要公式，再说明条件与代入，保留原证明链接。入口为 [derivations.html](derivations.html)，整本书与全文搜索同步收录。
- **逐行细算与阅读路线**：40 个核心单元增加 135 行“操作依据—中间式—含义”，39 个单元配学习目标与符号表；全部完整推导都有步骤导航。长推导中的前后按钮保持可用，路线链接可同步逐步状态；手机、打印和无脚本阅读保留中间计算。编辑入口见 [details/README.md](course/derivations/details/README.md)。
- **108 道练习与 108 道选择题，共 216 份详解**：每章三道单选题，覆盖概念、计算和适用条件辨析；新增 72 道四选一题，逐项解释每个选项。各题独立作答和重做，解答重列公式、条件、计算与检查，并链接正文推导和共用交互图解。整本、全文搜索、打印与无脚本阅读同步保留。
- **14 个可复现数值实例、15 组默认教学图像**：PNG 与 SVG、31 个原始数据表、参数、固定种子与科学检查记录。入口为 **models.html**。
- **36 幅本教程符号与结构示意**：每章一幅；第 01—07 章的自绘图收进可选补充框，其余就地展示。支持隐藏辅助提示、矢量放大、原锚点直达和整本打印。编辑入口见 [visuals/README.md](course/visuals/README.md)。
- **11 幅参考教材图**：来自 OpenStax 的 University Physics 第 1、3 卷，覆盖第 01—07 章的波包、概率、统计、晶胞、衍射、正常模和声子基础，并保留电子与超导原图。按 CC BY-NC-SA 4.0 用于非商业学习；原图英文配中文解读、符号映射、适用条件及必要的折叠依据。[来源与许可](assets/references/README.md)、[图像目录](models.html#textbook-gallery) 提供逐图记录与入口。基础章节优先显示教材图。
- **6 项新增参数研究、7 组仿真图**：SSH 端态与尺寸、Anderson 无序和 IPR、横场 Ising 有限谱隙、Hubbard 交换与双占据、蜂窝质量开隙、QWZ 相图与 Berry 曲率。每项在图旁增加可折叠的参考线/判据推导，重列用到的已有结论；保留 11 张原始表、有效配置与独立验证。[图像目录](models.html#study-gallery) 与相应章节、整本书同步。
- **14 项参数探究任务**：每个数值模型对应一项，包含预测、命令、数据列与检查。另有 **explore.html 参数探索教程**及已运行的 SSH 链长完整算例，整本阅读版同步收录。
- **36 组章节交互图解**：每章自测旁调参数、观察曲线、比较数值表并记录预测。默认 SVG 和读数构建时生成，关闭脚本仍可读，整本打印同步收录。
- **6 个基础交互实验**：紧束缚能带、单原子链声子、费米分布、Landau 自由能、SSH 色散与绕行、有限链衍射。
- **57 个中英术语、30 条公式速查**，附常用符号、单位和适用条件。
- **12 周主线加 6—8 周模型专题建议路线**与 **3 个综合项目**，可按基础调整进度。
- 章节导航、全文搜索（`Ctrl/Cmd+K`）、本机学习进度、深浅主题、手机布局、整本连续阅读与打印。

这是一条本科主干与部分研究生入口的自学路线。格林函数、RG、低维与拓扑等为入门导引，不能替代完整研究生课程；软物质、液体、非平衡多体与全部材料细节不在本教程范围内。所有交互演示和示例参数均不代表特定材料的实验数据。

## 目录

| 阶段 | 章节 | 主题 |
| --- | --- | --- |
| 建立语言 | 00—03 | 研究问题、数学、量子、统计 |
| 看见晶体 | 04—07 | 成键与结构、倒空间、振动、声子与热容 |
| 理解电子 | 08—12 | 自由气、Bloch、紧束缚、半导体、输运 |
| 走向多体 | 13—17 | 二次量子化、相互作用、磁性、相变、超导 |
| 连接现代主题 | 18—22 | 响应与格林函数、无序、拓扑、低维、计算 |
| 把理论用起来 | 23—24 | 实验联系、综合项目与后续路线 |
| 一维经典模型 | 25—30 | Ising 转移矩阵、横场 Ising、XX/XY/XXZ、SSH/Rice—Mele、Kitaev、Hubbard |
| 二维经典模型 | 31—35 | 方格、蜂窝、Ising Monte Carlo、XY/BKT、QWZ/Haldane |

## 修改与重建

源文件与生成页面都纳入 Git，便于直接阅读并追踪修改。各主要目录与每个模型均有 README，维护入口见 [docs/README.md](docs/README.md)：

```text
course/                中文课程源文件（Python 中的结构化 HTML / LaTeX）
course/assessments/    按章节组织的 216 道详细解答及选项分析
course/assessments/choices/  分阶段维护的 72 道补充选择题、选项与解析
course/derivations/    按阶段组织的推导、前提、定理条件及正文绑定
course/derivations/details/  分阶段维护的目标、符号与逐行中间计算
course/visuals/        按阶段组织的 36 幅 SVG 示意图源码与正文位置
tools/build.py         生成全部 HTML 和搜索索引
tools/render-math.cjs  构建时排版数学公式、复制本地字体
assets/style.css       响应式排版、主题与打印样式
assets/models.js       六个基础演示的纯数学函数
assets/teaching/       36 组章节图解的模型、排版、交互与说明
assets/derivations/    推导卡片、逐步阅读、直达展开与打印样式
assets/assessments/    选择题题组、独立题卡与手机/打印排版
assets/visuals/        示意图、参数研究卡片与提示交互的样式和脚本
assets/illustrations/ 每章独立子目录的生成 SVG
assets/references/    按教材组织的原图、裁切、署名与许可清单
assets/app.js          导航、搜索、进度、测验与 SVG 图
assets/vendor/katex/   随附排版样式、字体与第三方许可证
chapters/              生成的 36 个章节页面
index.html             首页入口
roadmap.html           学习路线
reference.html         概念、符号、公式
labs.html              交互实验
models.html            经典模型、仿真图像与复现入口
explore.html           参数探索方法、SSH 完整算例与 14 项任务
derivations.html       全书推导索引与论证类型说明
simulations/           模型、绘图、验证、环境与运行清单
simulations/<model>/   每个模型的定义、运行、验证与 README
simulations/<model>/results/  模型按日期归档的图像、数据与有效配置
simulations/common/    多模型共用算法与输出约定
simulations/studies.py 六项额外参数研究的运行、归档与验证入口
docs/README.md         文件归属与维护入口
docs/formula-origins.json  生成的正文公式、所属小节与推导入口清单
docs/visual-index.json  生成的示意图、正文位置与参数研究输出清单
test-results/          本地检查截图与临时诊断
resources.html         原始参考资料和范围说明
book.html              整本连续阅读，可打印为 PDF
```

维护环境需要 Python 3.9+、Node.js 22+、npm；构建脚本不需要第三方 Python 包。版本在 `package-lock.json` 中锁定。

```powershell
npm ci
npm run build
npm run check
```

只修改 CSS / 应用 JS 时不必重新生成正文；修改 `course/` 后运行构建。不要只修改生成的章节 HTML，下一次构建会覆盖它们。构建不会删除其他用户文件。

## 数值实例的重跑

阅读已经生成的图像不需要科学计算环境。若要重跑，需要 Python 3.11+ 和科学计算依赖；在根目录执行：

```powershell
python -m pip install -r simulations/requirements.txt
npm run simulate
npm run check:simulations
npm run build
```

每个模型的默认参数位于自身的 `config.json`；可用 `--config`、`--set` 与 `--sweep` 配置及扫描，实际参数随结果保存。`npm run check:parameters` 检查非默认配置与扫描接口。

从 [参数探索教程](explore.html) 跟做 SSH 链长算例，再完成模型章节的探究任务。维护这些命令后运行 `npm run build` 和 `npm run check:explorations`；后者需要科学计算依赖，检查教程命令的全部配置点与 SSH 已归档数据，不自动执行新的扫描。

只运行一个模型可用 `python simulations/run.py --model ssh`；已有 `--case ssh_open` 写法继续可用。详细参数、模型约定、随机种子、Monte Carlo 误差与计算限制见 [simulations/README.md](simulations/README.md)。常规 HTML 构建与快速检查仍只使用 Python 标准库，不会自动重新运行仿真。

新增参数图用 `python simulations/studies.py --model ssh` 单独重跑，或用 `--model all` 重跑六项。用 `--config` 提供 JSON 参数覆盖；新结果另建日期归档，不覆盖旧目录。`npm run check:studies` 独立核对已保存的数据。各研究的 `study.py`、`studies/` 参数与 `results/` 输出均在对应模型内，详见模型 README。

## 检查

`npm run check` 检查全部本地链接、锚点、HTML 关键结构、章节与练习数量、公式排版、正文及速查的推导绑定、整本覆盖，以及交互函数的解析极限和数值关系。标准库检查独立积分核对 Debye、Fermi 热窗、BCS 常数及固定密度 Sommerfeld 展开，用显式 Fock 矩阵核对 JW/Majorana 符号、用三条原始键核对蜂窝 Dirac 斜率。本次还以四态热迹核对 BCS 反常平均、归一本征向量核对二聚体双占据、有限差分核对 QWZ 曲率分子。结构覆盖不等于证明全部物理结论。

浏览器检查使用 Playwright 和独立的无头浏览器上下文。Windows 默认使用已安装的 Edge，其他平台使用 Playwright Chromium。另开终端先启动本地服务，再运行：

```powershell
npm run test:browser
```

可以用环境变量 `BASE_URL` 指定端口或 `BROWSER_CHANNEL` 指定已安装的 `chrome` / `msedge`。若没有可用浏览器，先运行 `npx playwright install chromium`。测试包括页面加载、公式、搜索、练习、进度、六个实验、手机菜单、打印和 `file://` 离线阅读；截图写入被 Git 忽略的 `test-results/`。

## Git 工作流程

仓库使用 `main` 主分支；没有配置远程仓库，也不会自动上传。建议每次按一个学习主题或功能提交：

```powershell
git status
git switch -c codex/improve-phonons
# 修改 course/ 或 assets/
npm run build
npm run check
git add course assets chapters *.html
git commit -m "docs: clarify the low-temperature phonon model"
git log --oneline
```

## 内容与引用

以标准模型独立撰写中文解释、算例与习题，不复制外部讲义全文或图片。页面链接到 David Tong、MIT OCW、TU Delft / QuTech 以及 Asbóth、Kitaev、Lieb/Wu、Qi/Wu/Zhang、Fukui/Hatsugai/Suzuki 等作者的原始课程资料。2026-12-03 补充核对 Kohn、Onsager、Yang 与 Toeplitz 数学作者资料，详见 `resources.html` 及各推导单元。

定义、公设、模型假设与计算结果分别说明。Bethe 根密度、二维 Ising 转移谱和强 Szegő 定理等高阶输入列出条件、引用与当前题目的代入步骤；定理应用不冒称从初等数学重证全部外部定理。读者可顺着单元末尾的资料继续证明细节。

KaTeX 0.19.1 及随附字体按 MIT 许可证分发，许可证保存在 `assets/vendor/katex/LICENSE`。Playwright 仅为开发检查依赖，不会在阅读时加载。网站没有账户、分析追踪或在线存储；学习进度与主题偏好仅保存于本机浏览器。

## 当前版本验证记录

2026-12-07 将每章选择题扩充到三道，并同步公式引用、逐项解析、独立答题、整本与搜索。以下包括本次 Windows 独立 Microsoft Edge 浏览器检查及项目已有数值验证记录：

- 45 个 HTML 页面及全部本地资源、页面链接和锚点完整性检查。
- 119 个推导单元、371 个步骤，覆盖 193 个正文小节与算例；112 个正文展示公式有来源入口，30 条速查精确定位，整本书同步。
- 76 条证明输入全部来自更早的阅读位置；它们与 90 处重复引用均在本处重列所用公式、条件及变量对应。逐章检查模式、首次目标和专用应用说明，拒绝前向或循环的证明依赖。
- 40 个单元的 135 行细算和 39 份目标/符号说明同步进入整本书；119 份步骤路线的锚点完整。检查逐步状态下的路线跳转、直接访问中间步骤、手机长式、无脚本中间计算和打印完整性。
- 216 道题的详细解答（含 108 道选择题）、36 组章节交互图解与整本书保持一致，默认图、表与公式可在脚本关闭时阅读。
- 参数探索教程、14 项章节任务与整本书保持一致；逐点检查教程命令的配置合法性，并核对 SSH 已归档数据、有效配置和两端态劈裂。
- 全部 LaTeX 公式构建时严格排版，包含可访问的 MathML；读取时无外部脚本或字体依赖。
- 六个交互模型的解析极限、对称性、归一化、带隙与部分 SI 数值算例检查。
- 36 组章节交互模型的 146 组默认及边界配置；逐章检查 108 道选择题、全部 396 个选项的反馈、单题重做与邻题状态隔离，并验证键盘选择、滑块恢复、手机与无脚本阅读。
- 继续使用 2026-12-02 已运行的 14 个经典模型实例与 15 组模型及输出验证，包含 Ising 全枚举、有限 JW、XX 自由极限、Hubbard 二聚体、BdG 粒子空穴对称、Chern 规范及网格和 Monte Carlo 小系统基准。本次教程同步核对既有 SSH 归档，没有重跑全部模型。
- 全部章节的推导卡片都位于相应正文小节或算例内，公式组后直接跟随折叠推导；索引锚点、原地键盘展开、逐步阅读、本章全开/全关及打印完整步骤；关闭脚本后仍可阅读。
- 1440×1000 桌面及 390×844 手机布局、搜索、测验、折叠解答、学习进度、主题、菜单和整本打印样式检查。
- 浏览器设置为断网后，以 `file://` 加载正文、公式、搜索和交互图。

这些检查验证页面和演示实现，不等于实际材料或所有理论结论已获实验验证。浏览器“打印为 PDF”的最终分页取决于本机打印设置；项目未附预生成 PDF。
