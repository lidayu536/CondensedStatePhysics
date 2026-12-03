# 推导阅读交互

`controller.js` 为正文公式/结论后的原生 `<details>` 加入逐步展开、前后阅读和本章全部展开。章首工具栏只控制所属章节中分散的卡片，不集中承载推导。直达 `#derive-*` 的链接仍自动打开对应正文卡片。默认 HTML 含所有步骤，无脚本时仍可读；打印保留正文位置并显示全部步骤。公式使用构建时 KaTeX，无联网依赖。

`style.css` 只负责来源入口、推导卡片和索引，不写模型或公式。内容在 [course/derivations](../../course/derivations/README.md)，生成器在 [tools/derivations.py](../../tools/derivations.py)。
