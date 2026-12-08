# 正文图像与读图交互

`style.css` 管理示意图、实际参数研究图与图像目录。示意图直接嵌入正文，数值图读取模型归档 PNG 并提供同名 SVG 放大入口；不在浏览器重新求解数值研究。

参考教材原图的读图卡片同样由此排版：保留原有英文标签，图外提供中文解读、符号对应、条件、原图链接与署名许可。来源数据在 [references/](../references/README.md)。窄屏在图内横向查看；打印保留来源而隐藏操作提示。

`controller.js` 允许读者隐藏/显示 `.diagram-note` 辅助提示，并将示意图的图解入口连接到本章共用交互控件。重要结构标签始终保留；无脚本时全部提示可见，打印也强制显示，不因屏幕状态漏内容。窄屏示意图采用局部横向查看保持文字大小，整页不溢出。

内容与绘图源见 [course/visuals](../../course/visuals/README.md)，生成资产见 [assets/illustrations](../illustrations/README.md)，数值研究由 `simulations/studies.py` 运行。网页集成见 [tools/visuals.py](../../tools/visuals.py)。
