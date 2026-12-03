# 章节交互图解

36 组小实验直接放在各章自测旁。它们是公式和有限状态计数的教学演示；正式数值仿真仍位于 simulations/ 各模型目录。

| 文件 | 职责 |
| --- | --- |
| `models.js` | 每章独立的控制参数、计算、曲线、读数与模型限制；可在 Node 中检查 |
| `render.js` | 共用 SVG 坐标、图例、标记和可访问的参数/结果表 |
| `controller.js` | 滑块、恢复初值、先预测后核对，不依赖网络 |
| `style.css` | 响应式、深浅主题与打印 |

构建器 [render-teaching.cjs](../../tools/render-teaching.cjs) 与浏览器使用同一套纯计算和排版函数。默认图、参数、数据表在构建时写入 HTML，关闭脚本仍可读。浏览器滑块改变后同步更新图、读数与表格；打印采用当前状态，说明中标明实际参数。

新增内容时同步 [逐题解答](../../course/assessments/README.md)，为关键解析极限补充检查。运行 `npm run build`、`npm run check` 与 `npm run test:browser`。图例区分线型，颜色不是唯一信息来源。
