# 推导阅读交互

`controller.js` 为原生 `<details>` 加入逐步展开、前后阅读和本章全部展开。直达 `#derive-*` 的链接会自动打开目标。默认 HTML 含所有步骤，无脚本时仍可读；打印 CSS 显示逐步模式暂时隐藏的步骤。公式使用构建时 KaTeX，无联网依赖。

`style.css` 只负责来源入口、推导卡片和索引，不写模型或公式。内容在 [course/derivations](../../course/derivations/README.md)，生成器在 [tools/derivations.py](../../tools/derivations.py)。
