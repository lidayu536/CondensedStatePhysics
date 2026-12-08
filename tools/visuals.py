"""Place schematic geometry and archived computations beside lesson reasoning."""
from functools import lru_cache
from html import escape as esc
import json
from pathlib import Path
import re
import struct

ROOT=Path(__file__).resolve().parents[1]

@lru_cache(maxsize=1)
def studies():
    return json.loads((ROOT/'simulations/study_catalog.json').read_text(encoding='utf-8'))['studies']

@lru_cache(maxsize=1)
def textbook():
    return json.loads((ROOT/'assets/references/openstax_up3/manifest.json').read_text(encoding='utf-8'))

def reference_figures(slug,section,prefix='',root='../'):
    book=textbook();figures=[]
    for r in book['figures']:
        if (r['chapter'],r['section'])!=(slug,section):continue
        minimum=min(r['width'],640)
        figures.append(f'<figure class="textbook-figure" id="{prefix}reference-{r["key"]}" data-textbook-figure="{r["key"]}"><header><span class="visual-kind">参考教材原图 · {book["book"]} · 图 {r["figure"]}</span><h3>{esc(r["title"])}</h3></header><div class="reference-image-scroll" tabindex="0" role="region" aria-label="教材原图；窄屏可在图内左右查看"><a href="{root}{r["path"]}" aria-label="打开教材原图放大"><img src="{root}{r["path"]}" width="{r["width"]}" height="{r["height"]}" loading="lazy" style="min-width:{minimum}px;max-width:{r["width"]}px" alt="{esc(r["title"],quote=True)}；OpenStax 原图 {r["figure"]}"></a></div><figcaption><p><strong>读图：</strong>{esc(r["reading"])}</p><p><strong>适用范围：</strong>{esc(r["limits"])}</p><p class="textbook-credit">来源：OpenStax, <cite>{book["book"]}</cite>，§{r["source_section"]}，图 {r["figure"]}（在线版以章节、图号定位）。© Rice University / OpenStax。<a href="{r["source_url"]}">教材原文</a> · <a href="{book["license_url"]}">{book["license"]}</a> · <a href="{root}assets/references/openstax_up3/README.md">裁切、转换与署名记录</a></p><p class="visual-links"><a href="{root}{r["path"]}">放大本地原图</a> · <a href="#{prefix}derive-{r["derive"]}">对照正文公式的推导</a></p></figcaption></figure>')
    return ''.join(figures)

def textbook_gallery():
    cards=[]
    for r in textbook()['figures']:
        cards.append(f'<li><a href="chapters/{r["chapter"]}.html#reference-{r["key"]}"><strong>OpenStax 图 {r["figure"]} · {esc(r["title"])}</strong></a><p>{esc(r["reading"])}</p></li>')
    return '<section id="textbook-gallery"><h2>先读参考教材里的经典图像</h2><p>优先使用可核对出处的教材原图，再用本教程示意图说明特定约定，用实际计算检验参数依赖。以下四图来自 OpenStax，随本地教程保存；英文标注配中文读图说明，每图注明原章节、图号、许可和改动。</p><ul class="textbook-index">'+''.join(cards)+'</ul></section>'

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
    return text[:end]+schematic(slug,prefix,root)+text[end:]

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
        textbook_figures=textbook()['figures'],textbook_figure_count=len(textbook()['figures']),
        schematic_count=len(SCHEMATICS),study_count=len(studies()),
        study_figure_groups=sum(p.endswith('.png') for s in studies() for p in s['figures']))
