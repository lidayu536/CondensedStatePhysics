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
| `assessments/` | 216 道题的逐题推导、公式、检查与选择题选项分析；[说明](assessments/README.md) |
| `assessments/choices/` | 72 道补充四选一题，与原概念题合为每章三题；[说明](assessments/choices/README.md) |
| `derivations/` | 每节正文与算例的推导、假设、定理条件、交叉引用和速查入口；[说明](derivations/README.md) |
| `derivations/details/` | 核心推导的学习目标、符号表与逐行中间计算；[说明](derivations/details/README.md) |
| `explorations.py` | 参数探索方法、14 项逐模型任务与 SSH 归档入口 |
| `supplements.py` | 中英术语、符号、公式与周计划 |

## 修改约定

正文通常为含 HTML/LaTeX 的 Python 原始字符串。同步维护模型假设、符号、推导、算例、三道练习及解答、自测与参考资料。章节用 `simulations=[案例 key, …]` 关联真实图像，避免硬编码结果路径。

每个正文小节和算例必须在 `derivations/` 用 `bind()` 连接到具体单元；每个新式子先说明定义/模型假设、前文输入或当前运算。前文结论通过 `derivations/reuse.py` 记录精确目标、必填公式、适用条件和代入；同一单元再次出现由 `derivations/recall.py` 重列本处所用的主要公式，再写当前应用并回链。读者不必翻页找被引用的式子，原证明也无需重新展开。卡片直接插入对应公式组/结论后的正文，特殊位置用 `derivations/placement.py` 指定，不集中到章后。定义、公设、近似和数学定理应明示身份。速查目标在 `derivations/reference.py`。构建器同步推导索引、整本书和含位置、输入、引用模式与重列公式的 `docs/formula-origins.json`，不能只改生成物。

从根目录执行 `npm run build`、`npm run check`。新增章节还需维护导入顺序、稳定 slug、阶段、先修关系、路线及检查中的章节数量。保留已有 slug，避免破坏书签和本机进度。

参见 [构建工具](../tools/README.md)、[仿真目录](../simulations/README.md)、[维护指南](../docs/README.md)。

## 参数探究的同步维护

`explorations.py` 集中保存任务与方法，构建器将同一份任务写入对应章节、explore.html、整本书与搜索索引。新增数值模型时必须同时新增任务；快速检查要求每个案例恰好对应一项。SSH 完整算例的表格直接读已归档 CSV，图像通过原路径引用，不复制结果文件。

命令或配置字段改变后，先构建再执行 `npm run check:explorations`。该检查需要科学计算依赖，逐点验证命令输入并核对已运行 SSH 算例，不重跑大型扫描；实际新扫描的结果仍需独立检查。
