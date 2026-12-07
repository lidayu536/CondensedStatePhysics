# 选择题题组排版

`style.css` 管理章末题组、目录、独立题卡及手机/打印布局。每章一组 `.quiz-bank`，其中每道 `.quick-quiz` 使用独立表单、radio 名称、结果区与详解 ID。

答题与重做继续使用 [app.js](../app.js) 中按题卡作用域绑定的处理器。新增题不创建重复图解；各题通过链接使用本章同一份交互图解。关闭脚本后仍能手动展开详解，打印版保留题干、选项和全部解析。

题目内容见 [choices/README.md](../../course/assessments/choices/README.md)，排版器见 [tools/assessments.py](../../tools/assessments.py)。修改交互后运行浏览器检查，验证重做一题不改变邻题。
