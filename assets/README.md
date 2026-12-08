# 静态资源

教程阅读时使用的本地样式、脚本与排版资源。

| 路径 | 用途 | 维护约定 |
| --- | --- | --- |
| `style.css` | 布局、手机、主题、打印 | 手工维护 |
| `app.js` | 导航、搜索、测验、进度、交互 SVG | 手工维护 |
| `models.js` | 六个交互实验的纯数学函数 | 手工维护，修改后运行快速检查 |
| `teaching/` | 36 组章节自测图解的纯模型、SVG、滑块、数据表与打印；[说明](teaching/README.md) |
| `derivations/` | 推导入口、逐步推演、卡片、索引与打印；[说明](derivations/README.md) |
| `assessments/` | 选择题题组、独立题卡与手机/打印布局 | [说明](assessments/README.md) |
| `visuals/` | 正文示意图与参数研究的排版、提示开关、打印 | [说明](visuals/README.md) |
| `illustrations/` | 36 章各自目录内的生成 SVG，图形源码在 course/visuals/ | [说明](illustrations/README.md) |
| `references/` | 优先选用的教材原图，按来源保存裁切、署名、许可与摘要 | [说明](references/README.md) |
| `search-index.js` | 全文搜索 | 由课程源码生成 |
| `favicon.svg` | 网站图标 | 手工维护 |
| `vendor/` | 第三方样式、字体、许可证 | [vendor/README.md](vendor/README.md) |

正式数值图保留在所属模型 results/figures/，不复制到 assets/；检查截图进 test-results/。CSS/应用 JS 修改通常无需重建正文；布局调整后检查手机、主题与打印。参见 [工具说明](../tools/README.md)。
