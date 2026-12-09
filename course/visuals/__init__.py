"""Authored, reproducible structural SVG illustrations (not simulation data)."""
from pathlib import Path
from .primitives import Canvas

SCHEMATICS={}
_DRAWINGS={}

def add(slug,section,key,title,caption,prompt,derive,drawing):
    assert slug not in SCHEMATICS
    SCHEMATICS[slug]=dict(section=section,key=key,title=title,caption=caption,
        prompt=prompt,derive=derive,path=f'assets/illustrations/{slug}/{key}.svg')
    _DRAWINGS[slug]=drawing

def write_all(root:Path):
    # Course chapter registration is lazy; this API also works on its own.
    from course import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
    from course.common import CHAPTERS
    from course.derivations import DERIVATIONS
    chapters={c['slug']:c for c in CHAPTERS}
    assert set(SCHEMATICS)==set(chapters)
    for slug,item in SCHEMATICS.items():
        assert 0<=item['section']<len(chapters[slug]['sections'])
        assert item['derive'] in DERIVATIONS[slug]
        c=Canvas(item['title'],item['caption'])
        _DRAWINGS[slug](c)
        target=root/item['path'];target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(c.svg(),encoding='utf-8')
    index=[
        '# 正文结构示意图索引','',
        '本目录由 course/visuals/ 的 Python 源码生成，每章一幅，共 36 幅。它们说明几何、自由度、基底或过程；不替代参数化数值计算，也不表示测量数据。各图的适用条件和定量限制写在章节正文图注中。','',
        '第 01—07 章以参考教材原图为主要配图；本目录在这些章节的自绘图作为可折叠补充保留，帮助核对本教程的符号和边界约定。教材来源见 [参考图说明](../references/README.md)。','',
        '文件按“章节 slug / 稳定英文图 ID.svg”分目录，便于逐模型扩充。不要直接修改生成的 SVG；先修改绘图函数和 SCHEMATICS 元数据，再调用 write_all(root)。所有图均为原生 SVG，不加载网络字体、脚本或外部图片。','',
        '重生方法和元数据约定见 [绘图源码说明](../../course/visuals/README.md)。图内标注 diagram-note 的文字属于可隐藏的辅助提示，模型的核心标签始终保留。','',
        '| 章节 | 示意图 | 正文小节（从 1 起） | 本地推导键 |',
        '| --- | --- | --- | --- |',
    ]
    for slug,item in SCHEMATICS.items():
        index.append(f'| {slug} | [{item["title"]}]({slug}/{item["key"]}.svg) | {item["section"]+1} | {item["derive"]} |')
    index.extend(['','新增章节或模型时，同步添加该章的绘图函数、元数据和相应推导。write_all 会检查章节覆盖、正文小节范围及推导键是否存在，并重写本索引。',''])
    (root/'assets/illustrations/README.md').write_text('\n'.join(index),encoding='utf-8')

from . import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
