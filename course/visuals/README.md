# 正文结构示意图源码

本子系统为 36 章各提供一幅中文结构图，帮助读者把公式中的格点、位移、局域态、配对关系和边界约定落实到具体对象。绘图只用 Python 标准库，生成原生 SVG。真实仿真曲线仍由 simulations/ 下各模型的参数化程序负责；这里不把示意曲线当作数值数据。

在仓库根目录执行：

    python -X utf8 -c "from pathlib import Path; from course.visuals import write_all; write_all(Path('.'))"

网站构建器可直接导入 SCHEMATICS 并调用 write_all(ROOT)。API 会自动注册课程源文件，校验全章覆盖、小节下标与本章推导键，然后写入 assets/illustrations/，同步更新其 README 图像索引。重复运行结果相同。

## 文件分工

| 源码 | 章节 | 主要几何或自由度 |
| --- | --- | --- |
| foundations.py | 00–03 | 能量窗、格点相位、Pauli 模标签、统计占据 |
| lattices.py | 04–07 | 晶胞基元、倒格子、二原子链、正常模 |
| electrons.py | 08–12 | 费米球热壳、Bragg 耦合、局域轨道、带边、散射 |
| collective.py | 13–17 | Fock 四态、虚双占据、畴壁、关联区域、磁场穿透 |
| modern.py | 18–22 | 因果时序、反向路径、Berry 回路、涡旋、守恒分块 |
| practice.py | 23–24 | 激活坐标变换、SSH 长度受控比较 |
| chains.py | 25–30 | 转移矩阵环、横场轴、交换、SSH 切口、Majorana、Hubbard 二聚体 |
| lattice_models.py | 31–35 | 方格键、蜂窝位移、局部翻转、wrap 绕数、Chern 条带 |
| primitives.py | 共用 | 线、箭头、格点、自旋与无 ID 的 SVG 输出 |
| __init__.py | 共用 | 元数据注册、校验、资产生成及索引生成 |
| study_notes.py | 数值图解 | 参数图的就地读图依据，由构建流程接入可折叠推导 |
| reference_notes.py | 教材图解 | 正常模边界与量子化能级的读图依据、前文公式重列及符号映射 |

## 元数据和扩展方法

SCHEMATICS 的键为章节 slug，每个值严格包含以下七个字段：

| 字段 | 用途 |
| --- | --- |
| section | 对应正文小节的零基下标；图应紧跟该小节相关内容 |
| key | 英文稳定 ID；图名和正文定位共同使用 |
| title | 面向学生的中文图题 |
| caption | 读图说明、物理条件以及示意/定量的区分 |
| prompt | 看图后可以预测、判断或解释的问题 |
| derive | 本章 course/derivations/ 已存在的推导键 |
| path | 从仓库根开始的 assets/illustrations/章节/图名.svg |

给相应阶段模块新增绘图函数 drawing(canvas)，再调用 add(slug, section, key, title, caption, prompt, derive, drawing)。新增整个阶段时，还需在 __init__.py 导入模块。一个章节目前配置一幅主结构图；若将来需要多幅，应先明确修改数据接口和构建器，避免悄悄覆盖现有键。

## 绘图约定与检查

- 全部画布为 720 × 380，正文标注至少 20px；采用离线系统中文字体。
- 所有图有 title、desc、role="img" 和 aria-label；不使用 id、外部图片、网络字体、脚本或 foreignObject。
- 蓝、红、绿用于区分对象；核心内容仍有文字、实线/虚线、框或位置差异，不能只依赖颜色。
- 可隐藏的辅助文字带 diagram-note 类。晶胞、子晶格、算符轴、端点配对和其他模型标签必须常驻。
- 曲线、箭头长短和能级高度若非按比例，图注应明确说明。示意自旋图不能声称是抽样构型；位移、相位、速度和量子传播振幅不能混用。
- 本教程 Kitaev 特殊点采用 H = −it Σ aⱼbⱼ₊₁，因此未配对端点是 b₁ 与 aL。蜂窝 δ₁ 朝物理负 y，屏幕向上为物理正 y。涡旋箭头表示序参量方向，不是粒子速度。
- 生成后检查 SVG XML、无危险/外部元素和确定性，再在浏览器测量所有 text 的 getBBox，并抽样查看复杂几何；自动边界检查不能替代物理审阅。

生成的图及章节索引见 [assets/illustrations/README.md](../../assets/illustrations/README.md)。

第 01—07 章优先使用 [参考教材图像](../../assets/references/README.md)。原自绘图在对应小节作为关闭的可选补充保留，说明本教程的格点、相位、自旋、晶胞和边界约定；不再作为这些章节的主要配图。教材选择由各书 manifest 的 `preferred_for_basics` 标记，构建、图像索引、整本和浏览器检查共同读取；已有图像锚点仍可打开补充框。
