# 参考教材图像

按教材独立建目录。每个来源保存原图/裁切图、图号、来源链接、许可、改动说明与文件摘要；正文只引用本地文件，离线不请求外站。

优先顺序：可核对出处且许可允许的教材原图 → 解释本教程特定约定的自绘示意图 → 验证模型和参数依赖的实际仿真图。教材插图与仿真结果在图题中明确区分；不把教材曲线宣称为本教程运行结果。

- [OpenStax University Physics Volume 3](openstax_up3/README.md)：10 幅图（含有记录的分面裁切），覆盖基础量子、统计、晶体、衍射、电子与超导。
- [OpenStax University Physics Volume 1](openstax_up1/README.md)：1 幅正常模图，帮助理解晶格振动的模式与边界条件。
- 自绘源码：[course/visuals/](../../course/visuals/README.md)。
- 参数研究：[simulations/](../../simulations/README.md)。

新增教材前核对其具体版本及单图信用说明，保留英文图内标注，在图外补中文解读及与本文符号的映射。来源不明的图片先保留参考链接。截取图形时保留坐标、图例和面板标签，记录裁切框，不修改科学内容。

两卷图片均按 CC BY-NC-SA 4.0 非商业使用。书目在 [catalog.json](catalog.json)，各书有独立 manifest、figures/ 和 README。导入器支持 `--book` 指定书目和 `--missing` 只下载新图、校验已有图；普通构建仅引用本地图。第 01—07 章以这七幅教材图为主，旧自绘符号图作为可折叠补充，原锚点仍可直达。
