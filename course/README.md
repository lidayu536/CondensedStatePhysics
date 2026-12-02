# 课程源码

中文正文、推导、习题与引用的编辑入口。`chapters/` 与根目录 HTML 是生成的阅读页面。

| 文件 | 章节或职责 |
| --- | --- |
| `common.py` | 阶段、参考资料、章节列表及辅助函数 |
| `foundations.py` | 00—03：导读、数学、量子、统计 |
| `lattices.py` | 04—07：晶体、倒空间、振动、声子 |
| `electrons.py` | 08—12：费米气、能带、半导体、输运 |
| `collective.py` | 13—17：二次量子化、相互作用、磁性、相变、超导 |
| `modern.py` | 18—22：响应、无序、拓扑、低维、计算 |
| `practice.py` | 23—24：实验与综合项目 |
| `chains.py` | 25—30：一维经典模型 |
| `lattice_models.py` | 31—35：二维经典模型 |
| `supplements.py` | 中英术语、符号、公式与周计划 |

## 修改约定

正文通常为含 HTML/LaTeX 的 Python 原始字符串。同步维护模型假设、符号、推导、算例、三道练习及解答、自测与参考资料。章节用 `simulations=[案例 key, …]` 关联真实图像，避免硬编码结果路径。

从根目录执行 `npm run build`、`npm run check`。新增章节还需维护导入顺序、稳定 slug、阶段、先修关系、路线及检查中的章节数量。保留已有 slug，避免破坏书签和本机进度。

参见 [构建工具](../tools/README.md)、[仿真目录](../simulations/README.md)、[维护指南](../docs/README.md)。
