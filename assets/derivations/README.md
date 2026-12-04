# 推导阅读交互

`controller.js` 为正文公式/结论后的原生 `<details>` 加入逐步展开、前后阅读和本章全部展开。完整卡片先列前文输入与条件，再给当前步骤；重复卡片只有应用说明和回链，不创建逐步控件。章首工具栏控制所属章节的两类卡片，不集中承载推导。直达 `#derive-*` 的链接仍自动打开正文卡片，整本书的回链保持在同一文档内。默认 HTML 含全部内容，无脚本时仍可手动展开并沿链接阅读；打印显示所有卡片及完整步骤。公式使用构建时 KaTeX，无联网依赖。

`style.css` 只负责来源入口、推导卡片和索引，不写模型或公式。内容在 [course/derivations](../../course/derivations/README.md)，生成器在 [tools/derivations.py](../../tools/derivations.py)。
