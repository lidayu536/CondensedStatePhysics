"""Render authored derivations, adjacent source links and the origin inventory."""
import html
import re
from course.common import CHAPTERS,REFERENCES,PARTS
from course.derivations import DERIVATIONS,BINDINGS

esc=html.escape
DISPLAY=re.compile(r'\\\[(.*?)\\\]',re.S)

def ordered_units(slug):
    """Follow the lesson order even when a later edit adds a new unit."""
    b=BINDINGS[slug]
    keys=dict.fromkeys(k for group in [*b['sections'],b['example']] for k in group)
    return [(key,DERIVATIONS[slug][key]) for key in keys]

def equation_block(equation):
    """Put long, independent top-level relations on separate math lines."""
    parts=[];start=depth=0
    if len(equation)>100 and r'\begin{' not in equation:
        for match in re.finditer(r'[{}]|,\s*\\(?:qquad|quad)\s*',equation):
            token=match.group()
            if token=='{':depth+=1
            elif token=='}':depth-=1
            elif depth==0:
                parts.append(equation[start:match.start()])
                start=match.end()
    if parts:
        parts.append(equation[start:])
        equation=r'\begin{gathered}'+r'\\'.join(parts)+r'\end{gathered}'
    return r'\['+equation+r'\]'

def source_links(slug,keys,prefix='',label='推导与依据'):
    links=''.join(f'<a href="#{prefix}derive-{key}">{esc(DERIVATIONS[slug][key]["title"])}</a>' for key in keys)
    return f'<nav class="derivation-source" aria-label="{label}"><span>{label}：</span>{links}</nav>'

def explained_text(slug,text,keys,prefix=''):
    """Every displayed result gets an adjacent path to its derivation."""
    return DISPLAY.sub(lambda m:m.group(0)+source_links(slug,keys,prefix,'这个式子怎么来'),text)

def gallery(slug,prefix='',root='../'):
    cards=[]
    for key,d in ordered_units(slug):
        anchor=f'{prefix}derive-{key}'
        steps=''.join(f'<li class="derivation-step"><h4><span>第 {i+1} 步</span>{esc(st["title"])}</h4><p>{esc(st["text"])}</p>'+(equation_block(st['equation']) if st['equation'] else '')+'</li>' for i,st in enumerate(d['steps']))
        refs=''.join(f'<li><a href="{REFERENCES[r][1]}" target="_blank" rel="noopener noreferrer">{esc(REFERENCES[r][0])}</a></li>' for r in d['refs'])
        deps=[]
        for dep in d['depends']:
            chapter,unit=dep.split('/')
            dest=f'#{chapter}-derive-{unit}' if prefix else f'{root}chapters/{chapter}.html#derive-{unit}'
            deps.append(f'<a href="{dest}">{esc(DERIVATIONS[chapter][unit]["title"])}</a>')
        uses=[(i,t) for i,(t,_) in enumerate(next(c for c in CHAPTERS if c['slug']==slug)['sections']) if key in BINDINGS[slug]['sections'][i]]
        back=' · '.join(f'<a href="#{prefix}section-{i}">{esc(t)}</a>' for i,t in uses)
        cards.append(f'<details class="derivation-card" id="{anchor}"><summary><span class="derivation-kind">{esc(d["kind"])}</span><strong>{esc(d["title"])}</strong><span class="derivation-step-count">{len(d["steps"])} 步</span></summary><div class="derivation-content"><p class="derivation-assumptions"><strong>从哪里出发：</strong>{esc(d["assumptions"])}</p><div class="derivation-step-tools" hidden><button type="button" data-step-mode>逐步推演</button><button type="button" data-step-prev hidden>上一步</button><button type="button" data-step-next hidden>下一步</button><output aria-live="polite"></output></div><ol class="derivation-steps">{steps}</ol><aside class="derivation-check"><strong>怎样检查、何时适用</strong><p>{esc(d["checks"])}</p></aside>'+(f'<p class="derivation-dependencies"><strong>接着看：</strong>{" · ".join(deps)}</p>' if deps else '')+(f'<div class="derivation-refs"><strong>本单元使用的定理与资料</strong><ul>{refs}</ul></div>' if refs else '')+f'<p class="derivation-back">回到正文：{back}</p></div></details>')
    return f'<section class="derivation-gallery" id="{prefix}derivations"><p class="eyebrow">FOLLOW THE REASONING</p><h2>推导与依据：把中间步骤接起来</h2><p>先读前提，再独立算下一步。可展开完整计算，也可选择逐步推演；定义、模型假设、近似和外部定理会分别说明。长公式可横向滑动查看。<a href="{root}derivations.html">全书推导索引与阅读方法</a> · <a href="#{prefix}selftest">用本章交互图解检验预测</a>。</p><div class="derivation-gallery-tools" hidden><button type="button" data-derive-expand>展开本章全部推导</button><button type="button" data-derive-collapse>收起本章全部推导</button></div>{"".join(cards)}</section>'

def index_page():
    groups=[]
    for part,(title,_) in enumerate(PARTS):
        chapters=[]
        for chapter in CHAPTERS:
            if chapter['part']!=part:continue
            slug=chapter['slug']
            units=''.join(f'<li><a href="chapters/{slug}.html#derive-{key}">{esc(d["title"])}</a><span>{esc(d["kind"])} · {len(d["steps"])} 步</span></li>' for key,d in ordered_units(slug))
            chapters.append(f'<article><h3><a href="chapters/{slug}.html">{esc(chapter["title"])}</a></h3><ul>{units}</ul></article>')
        groups.append(f'<section class="derivation-index-group"><h2>{esc(title)}</h2>{"".join(chapters)}</section>')
    count=sum(map(len,DERIVATIONS.values()))
    return f'''<div class="page-wrap narrow derivation-index"><p class="eyebrow">FROM ASSUMPTIONS TO RESULTS</p><h1>每一个结果，都有来路。</h1><p class="lead">36 章、{count} 个推导单元。从能量与概率的定义，到一维链、二维相变和拓扑不变量，沿着前提、中间运算和检验逐步阅读。</p><section class="derivation-guide"><h2>怎样判断自己真的看懂了</h2><ol><li>先遮住下一步，说出这里已知什么、准备求什么。</li><li>每次变换说明用了哪条定义、恒等式或近似，检查单位、正负号和归一化。</li><li>推完后改变一个前提：边界、维数、温度、填充或对称性。判断结论是否仍成立，再用章节图解调参验证。</li></ol><div class="table-scroll"><table><caption>不同内容为什么需要不同的论证</caption><thead><tr><th>内容</th><th>需要交代的依据</th><th>阅读时问什么</th></tr></thead><tbody><tr><td>定义与公设</td><td>符号约定、量子统计或测量规则</td><td>这是出发点，还是由别的式子推出的？</td></tr><tr><td>模型与近似</td><td>保留自由度、小参数、截断项</td><td>删掉了什么，在哪个极限可控？</td></tr><tr><td>代数与积分</td><td>代入、求导、求和、对角化的中间式</td><td>我能自己补完相邻两步吗？</td></tr><tr><td>精确解与定理应用</td><td>定理条件、输入表达式、代入和极限</td><td>哪个数学结论被调用，何时不可使用？</td></tr><tr><td>数值与实验判断</td><td>观测定义、误差、尺寸和独立核对</td><td>这些数据足以支持多强的结论？</td></tr></tbody></table></div><p>高级单元会明确调用 Bethe 根方程、Toeplitz 行列式渐近等数学输入，并展开其在当前模型中的运算。这些单元属于定理应用，不冒称从初等微积分重证全部外部定理；原始论文与作者讲义放在相应单元末尾。</p><p>正文每个展示公式旁都有入口，每节末尾也有依据链接。章节中的折叠卡片支持逐步推演；不开脚本仍能展开全部文字、公式。整本阅读与打印会保留全部步骤。</p></section>{"".join(groups)}<p><a href="reference.html#formulas">公式速查与精确推导入口</a> · <a href="docs/formula-origins.json">下载正文公式来源清单</a> · <a href="labs.html">结合交互图解继续学习</a></p></div>'''

def origin_inventory():
    rows=[]
    for c in CHAPTERS:
        slug=c['slug']
        for i,(title,text) in enumerate(c['sections']):
            keys=BINDINGS[slug]['sections'][i]
            rows.append(dict(chapter=slug,section=i,title=title,formulas=DISPLAY.findall(text),derivations=[f'chapters/{slug}.html#derive-{k}' for k in keys]))
        rows.append(dict(chapter=slug,section='example',title=c['example'][0],formulas=DISPLAY.findall(c['example'][1]),derivations=[f'chapters/{slug}.html#derive-{k}' for k in BINDINGS[slug]['example']]))
    return dict(scope='正文小节及算例的展示公式；逐步推导、自测详解和交互图解在各自内容中解释，不重复递归登记。结构覆盖不等于科学证明。',chapters=len(CHAPTERS),units=sum(map(len,DERIVATIONS.values())),sections=rows)
