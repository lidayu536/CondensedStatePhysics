"""Place schematic geometry and archived computations beside lesson reasoning."""
from functools import lru_cache
from html import escape as esc
import json
from pathlib import Path
import re
import struct
from tools.reference_assets import reference_books,reference_records,preferred_basics

ROOT=Path(__file__).resolve().parents[1]

@lru_cache(maxsize=1)
def studies():
    return json.loads((ROOT/'simulations/study_catalog.json').read_text(encoding='utf-8'))['studies']

def reference_figures(slug,section,prefix='',root='../'):
    from course.visuals.reference_notes import NOTES
    books={b['key']:b for b in reference_books()};figures=[]
    for r in reference_records():
        if (r['chapter'],r['section'])!=(slug,section):continue
        book=books[r['book_key']]
        minimum=min(r['width'],640)
        basis=''
        if r.get('basis'):
            basis=f'<details class="reference-basis"><summary>展开读图依据与本教程的约定</summary><div>{NOTES[r["basis"]]}</div></details>'
        figures.append(
            f'<figure class="textbook-figure" id="{prefix}reference-{r["key"]}" data-textbook-figure="{r["key"]}">'
            f'<header><span class="visual-kind">参考教材原图 · {esc(book["book"])} · 图 {esc(r["figure"])}</span><h3>{esc(r["title"])}</h3></header>'
            f'<div class="reference-image-scroll" tabindex="0" role="region" aria-label="教材原图；窄屏可在图内左右查看"><a href="{root}{r["path"]}" aria-label="打开教材原图放大">'
            f'<img src="{root}{r["path"]}" width="{r["width"]}" height="{r["height"]}" loading="lazy" style="min-width:{minimum}px;max-width:{r["width"]}px" alt="{esc(r["title"],quote=True)}；OpenStax 原图 {esc(r["figure"])}"></a></div>'
            f'<figcaption><p><strong>读图：</strong>{esc(r["reading"])}</p><p><strong>适用范围：</strong>{esc(r["limits"])}</p>{basis}'
            f'<p class="textbook-credit">来源：OpenStax, <cite>{esc(book["book"])}</cite>，§{esc(r["source_section"])}，图 {esc(r["figure"])}（在线版以章节、图号定位）。© Rice University / OpenStax。'
            f'<a href="{r["source_url"]}">教材原文</a> · <a href="{book["license_url"]}">{book["license"]}</a> · <a href="{root}{book["readme"]}">裁切、转换与署名记录</a></p>'
            f'<p class="visual-links"><a href="{root}{r["path"]}">放大本地原图</a> · <a href="#{prefix}derive-{r["derive"]}">对照正文公式的推导</a></p></figcaption></figure>')
    return ''.join(figures)

def textbook_gallery():
    cards=[]
    books={b['key']:b for b in reference_books()}
    for r in sorted(reference_records(),key=lambda r:(r['chapter'],r['section'])):
        cards.append(f'<li><a href="chapters/{r["chapter"]}.html#reference-{r["key"]}"><strong>{esc(books[r["book_key"]]["book"])} 图 {r["figure"]} · {esc(r["title"])}</strong></a><p>{esc(r["reading"])}</p></li>')
    return f'<section id="textbook-gallery"><h2>先读参考教材里的经典图像</h2><p>优先使用可核对出处的教材原图，再用本教程示意图说明特定约定，用实际计算检验参数依赖。共 {len(cards)} 幅教材图，覆盖第 01—07 章基础知识及电子、超导主题；英文标注配中文解读，每图注明原章节、图号、许可和改动。基础章节的自绘符号图放在可折叠补充框中。</p><ul class="textbook-index">'+''.join(cards)+'</ul></section>'

def schematic(slug,prefix='',root='../'):
    from course.visuals import SCHEMATICS
    record=SCHEMATICS[slug]
    svg=(ROOT/record['path']).read_text(encoding='utf-8')
    svg=re.sub(r'<\?xml.*?\?>','',svg,flags=re.S).strip()
    return f'<figure class="lesson-schematic" id="{prefix}schematic-{record["key"]}" data-schematic="{slug}"><header><span class="visual-kind">结构与过程示意</span><h3>{esc(record["title"])}</h3><button type="button" class="diagram-toggle" aria-pressed="false" hidden>隐藏辅助提示</button></header><div class="schematic-scroll" tabindex="0" role="region" aria-label="{esc(record["title"],quote=True)}；窄屏可横向查看">{svg}</div><figcaption><p>{esc(record["caption"])}</p><p class="visual-prompt"><strong>先看图想一想：</strong>{esc(record["prompt"])}</p><p class="visual-links"><a href="{root}{record["path"]}">打开矢量图放大</a> · <a href="#{prefix}derive-{record["derive"]}">对照本处公式的推导</a> · <a href="#{prefix}quiz-explorer" data-open-explorer>进入本章交互图解</a></p></figcaption></figure>'

def illustrated_text(slug,section,text,prefix='',root='../'):
    """Insert after the first intro paragraph, after derivation placement is fixed."""
    from course.visuals import SCHEMATICS
    if SCHEMATICS[slug]['section']!=section:return text
    # Some lessons open with a displayed formula, whose collapsed proof precedes
    # the first ordinary paragraph. Never insert the main diagram inside it.
    depth=0;end=0
    for part in re.finditer(r'</?details\b[^>]*>|<p\b[^>]*>.*?</p>',text,re.S):
        token=part.group()
        if token.startswith('</details'):depth-=1
        elif token.startswith('<details'):depth+=1
        elif depth==0:
            end=part.end();break
    drawing=schematic(slug,prefix,root)
    if slug in preferred_basics():
        drawing=f'<details class="supplementary-schematic" data-schematic-supplement="{slug}"><summary>补充图：本教程的符号与模型约定（自绘，可选阅读）</summary>{drawing}</details>'
    return text[:end]+drawing+text[end:]

def study_card(study,prefix='',root='../'):
    from course.visuals.study_notes import NOTES
    target,body=NOTES[study['model']]
    basis=f'<details class="study-basis" id="{prefix}study-basis-{study["key"]}"><summary>展开读图依据：这些参考线与判据怎样得到</summary><div>{body}<p><a href="#{prefix}derive-{target}">对照本章已推导的主要结论</a></p></div></details>'
    figures=[]
    for path in study['figures']:
        if not path.endswith('.png'):continue
        width,height=struct.unpack('>II',(ROOT/path).read_bytes()[16:24])
        note=study.get('figure_notes',{}).get(path,study['reading'])
        figures.append(f'<figure class="study-figure"><a href="{root}{path[:-4]}.svg"><img src="{root}{path}" width="{width}" height="{height}" loading="lazy" alt="{esc(study["title"],quote=True)}；{esc(note,quote=True)}"></a><figcaption><strong>读图：</strong>{esc(note)} <a href="{root}{path[:-4]}.svg">打开矢量图</a></figcaption></figure>')
    figures.append(basis)
    data=''.join(f'<li><a href="{root}{p}" download>{esc(Path(p).name)}</a></li>' for p in study['data'])
    parameters=study['parameters'] if isinstance(study['parameters'],str) else json.dumps(study['parameters'],ensure_ascii=False)
    effective=f'<a href="{root}{study["effective_config"]}">实际运行的完整参数</a>'
    return f'<aside class="supplementary-study" id="{prefix}study-{study["key"]}" data-numerical-study="{study["key"]}"><p class="visual-kind">实际计算 · 参数依赖</p><h3>{esc(study["title"])}</h3><p>{esc(study["method"])}</p><p><strong>计算条件：</strong>{esc(parameters)}</p>'+''.join(figures)+f'<p class="study-reading">{esc(study["reading"])}</p><p class="study-limit"><strong>这组数据说明到哪里：</strong>{esc(study["limits"])}</p><details class="study-reproduce"><summary>查看参数、原始数据和复现方法</summary><div><p>在仓库根目录运行。研究结果按模型独立归档，以下命令会创建新的运行目录；普通网页构建只读取已保存结果。</p><pre><code>python simulations/studies.py --model {study["model"]} --config {esc(study["effective_config"])}</code></pre><p><a href="{root}{study["config_source"]}">本研究可调参数</a> · {effective} · <a href="{root}{study["source"]}">计算与绘图源码</a> · <a href="{root}{study["manifest"]}">实际运行清单</a> · <a href="{root}{study["validation"]}">本研究验收结果</a></p><ul>{data}</ul></div></details></aside>'

def section_studies(slug,section,prefix='',root='../'):
    return ''.join(study_card(s,prefix,root) for s in studies() if (s['chapter'],s['section'])==(slug,section))

def gallery():
    from course.common import CHAPTERS
    from course.visuals import SCHEMATICS
    titles={c['slug']:c['title'] for c in CHAPTERS}
    cards=[]
    for s in studies():
        png=next(p for p in s['figures'] if p.endswith('.png'))
        cards.append(f'<article class="model-gallery-card"><a href="chapters/{s["chapter"]}.html#study-{s["key"]}"><img src="{png}" loading="lazy" alt="{esc(s["title"],quote=True)}"><h3>{esc(s["title"])}</h3></a><p>{esc(s["reading"])}</p></article>')
    index=''.join(f'<li><a href="chapters/{slug}.html#schematic-{s["key"]}"><strong>{esc(titles[slug])}</strong><span>{esc(s["title"])}</span></a></li>' for slug,s in SCHEMATICS.items())
    return '<section id="study-gallery"><h2>继续看参数怎样改变结果</h2><p>以下研究已实际运行，提供逐点数据、有效参数与验收记录。与原有默认图配合，比较尺寸、无序、外场、相互作用及拓扑质量的依赖。</p><div class="study-gallery">'+''.join(cards)+'</div></section><section id="schematic-gallery"><h2>每章一幅结构与过程示意</h2><p>这些示意图帮助辨认自由度、几何、边界和运算过程；图中未按尺度的距离或箭头不充当数值结果。进入正文后可隐藏辅助提示，先自己解释，再对照推导。</p><ul class="schematic-index">'+index+'</ul></section>'

def inventory():
    from course.visuals import SCHEMATICS
    return dict(schematics=[dict(chapter=k,**v) for k,v in SCHEMATICS.items()],studies=studies(),
        textbook_figures=reference_records(),textbook_figure_count=len(reference_records()),
        textbooks=[{k:b[k] for k in ('key','book','manifest','readme','license','license_url')} for b in reference_books()],
        supplementary_schematics=sorted(preferred_basics()),
        schematic_count=len(SCHEMATICS),study_count=len(studies()),
        study_figure_groups=sum(p.endswith('.png') for s in studies() for p in s['figures']))
