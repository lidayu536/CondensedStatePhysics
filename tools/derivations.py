"""Render collapsible derivations in the lesson flow and record their locations."""
import html
import re
from course.common import CHAPTERS,REFERENCES,PARTS
from course.derivations import DERIVATIONS,BINDINGS
from course.derivations.placement import INLINE_PLACEMENTS

esc=html.escape
DISPLAY=re.compile(r'\\\[(.*?)\\\]',re.S)
FORMULA_GROUP=re.compile(r'(?:\\\[.*?\\\]\s*)+',re.S)
PARAGRAPH=re.compile(r'<p\b[^>]*>.*?</p>',re.S)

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

def inline_plan(slug,section,text,keys):
    """Return insertion offsets; consecutive equations share one card group."""
    groups=list(FORMULA_GROUP.finditer(text))
    paragraphs=list(PARAGRAPH.finditer(text))
    custom=INLINE_PLACEMENTS.get((slug,section))
    if custom:
        plan=[]
        for kind,index,items in custom:
            matches=groups if kind=='formula' else paragraphs
            assert set(items)<=set(keys),(slug,section,items)
            plan.append((matches[index].end(),kind,index,items))
        assert {k for _,_,_,items in plan for k in items}==set(keys)
        return sorted(plan,key=lambda item:item[0])
    if groups:return [(m.end(),'formula',i,keys) for i,m in enumerate(groups)]
    end=paragraphs[-1].end() if paragraphs else len(text)
    return [(end,'paragraph',len(paragraphs)-1,keys)]

class InlineDerivations:
    def __init__(self,slug,prefix='',root='../'):
        self.slug=slug;self.prefix=prefix;self.root=root;self.seen=set()

    def register(self,section,kind,index,keys):
        where=f'{"example" if section=="example" else "section-"+str(section)}-{kind}-{index}'
        items=[]
        for key in keys:
            primary=key not in self.seen
            anchor=f'{self.prefix}derive-{key}'+('' if primary else f'-at-{where}')
            items.append(dict(key=key,anchor=anchor,primary=primary))
            self.seen.add(key)
        return where,items

    def card(self,item):
        key=item['key'];d=DERIVATIONS[self.slug][key];anchor=item['anchor']
        steps=''.join(f'<li class="derivation-step"><h4><span>第 {i+1} 步</span>{esc(st["title"])}</h4><p>{esc(st["text"])}</p>'+(equation_block(st['equation']) if st['equation'] else '')+'</li>' for i,st in enumerate(d['steps']))
        refs=''.join(f'<li><a href="{REFERENCES[r][1]}" target="_blank" rel="noopener noreferrer">{esc(REFERENCES[r][0])}</a></li>' for r in d['refs'])
        deps=[]
        for dep in d['depends']:
            chapter,unit=dep.split('/')
            dest=f'#{chapter}-derive-{unit}' if self.prefix else f'{self.root}chapters/{chapter}.html#derive-{unit}'
            deps.append(f'<a href="{dest}">{esc(DERIVATIONS[chapter][unit]["title"])}</a>')
        return f'<details class="derivation-card" id="{anchor}" data-derivation-unit="{key}" data-derivation-primary="{str(item["primary"]).lower()}"><summary><span class="derivation-kind">{esc(d["kind"])}</span><strong>推导与依据：{esc(d["title"])}</strong><span class="derivation-step-count">{len(d["steps"])} 步</span></summary><div class="derivation-content"><p class="derivation-assumptions"><strong>从哪里出发：</strong>{esc(d["assumptions"])}</p><div class="derivation-step-tools" hidden><button type="button" data-step-mode>逐步推演</button><button type="button" data-step-prev hidden>上一步</button><button type="button" data-step-next hidden>下一步</button><output aria-live="polite"></output></div><ol class="derivation-steps">{steps}</ol><aside class="derivation-check"><strong>怎样检查、何时适用</strong><p>{esc(d["checks"])}</p></aside>'+(f'<p class="derivation-dependencies"><strong>接着看：</strong>{" · ".join(deps)}</p>' if deps else '')+(f'<div class="derivation-refs"><strong>本单元使用的定理与资料</strong><ul>{refs}</ul></div>' if refs else '')+'</div></details>'

    def explain(self,text,keys,section):
        result=[];start=0
        for end,kind,index,items in inline_plan(self.slug,section,text,keys):
            where,registered=self.register(section,kind,index,items)
            result.extend([text[start:end],f'<div class="derivation-inline" data-derivation-location="{where}" data-derivation-after="{kind}">',*(self.card(item) for item in registered),'</div>'])
            start=end
        result.append(text[start:])
        return ''.join(result)

def controls(prefix='',root='../'):
    return f'<aside class="derivation-toolbar" id="{prefix}derivations"><p>公式和结论后的“推导与依据”可就地展开，支持逐步推演；长公式可横向滑动。<a href="{root}derivations.html">全书推导索引</a></p><div class="derivation-controls" hidden><button type="button" data-derive-expand>展开本章全部推导</button><button type="button" data-derive-collapse>收起本章全部推导</button></div></aside>'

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
    return f'''<div class="page-wrap narrow derivation-index"><p class="eyebrow">FROM ASSUMPTIONS TO RESULTS</p><h1>每一个结果，都有来路。</h1><p class="lead">36 章、{count} 个推导单元。从能量与概率的定义，到一维链、二维相变和拓扑不变量，沿着前提、中间运算和检验逐步阅读。</p><section class="derivation-guide"><h2>怎样判断自己真的看懂了</h2><ol><li>先遮住下一步，说出这里已知什么、准备求什么。</li><li>每次变换说明用了哪条定义、恒等式或近似，检查单位、正负号和归一化。</li><li>推完后改变一个前提：边界、维数、温度、填充或对称性。判断结论是否仍成立，再用章节图解调参验证。</li></ol><div class="table-scroll"><table><caption>不同内容为什么需要不同的论证</caption><thead><tr><th>内容</th><th>需要交代的依据</th><th>阅读时问什么</th></tr></thead><tbody><tr><td>定义与公设</td><td>符号约定、量子统计或测量规则</td><td>这是出发点，还是由别的式子推出的？</td></tr><tr><td>模型与近似</td><td>保留自由度、小参数、截断项</td><td>删掉了什么，在哪个极限可控？</td></tr><tr><td>代数与积分</td><td>代入、求导、求和、对角化的中间式</td><td>我能自己补完相邻两步吗？</td></tr><tr><td>精确解与定理应用</td><td>定理条件、输入表达式、代入和极限</td><td>哪个数学结论被调用，何时不可使用？</td></tr><tr><td>数值与实验判断</td><td>观测定义、误差、尺寸和独立核对</td><td>这些数据足以支持多强的结论？</td></tr></tbody></table></div><p>高级单元会明确调用 Bethe 根方程、Toeplitz 行列式渐近等数学输入，并展开其在当前模型中的运算。这些单元属于定理应用，不冒称从初等微积分重证全部外部定理；原始论文与作者讲义放在相应单元末尾。</p><p>推导与依据直接放在相应公式组或结论之后，点击即可就地展开，再收起继续阅读。相同推导再次用到时也能在当地展开；全部内容由同一份课程源文件维护。折叠卡片支持逐步推演，不开脚本仍能阅读；整本阅读与打印保留同样的正文位置。</p></section>{"".join(groups)}<p><a href="reference.html#formulas">公式速查与精确推导入口</a> · <a href="docs/formula-origins.json">下载正文公式来源清单</a> · <a href="labs.html">结合交互图解继续学习</a></p></div>'''

def origin_inventory():
    rows=[]
    for c in CHAPTERS:
        slug=c['slug']
        inline=InlineDerivations(slug)
        for i,(title,text) in enumerate(c['sections']):
            keys=BINDINGS[slug]['sections'][i]
            placements=[]
            for _,kind,index,items in inline_plan(slug,i,text,keys):
                location,registered=inline.register(i,kind,index,items)
                placements.append(dict(location=location,after=kind,units=registered))
            rows.append(dict(chapter=slug,section=i,title=title,formulas=DISPLAY.findall(text),derivations=[f'chapters/{slug}.html#derive-{k}' for k in keys],inline=placements))
        text=c['example'][1];keys=BINDINGS[slug]['example'];placements=[]
        for _,kind,index,items in inline_plan(slug,'example',text,keys):
            location,registered=inline.register('example',kind,index,items)
            placements.append(dict(location=location,after=kind,units=registered))
        rows.append(dict(chapter=slug,section='example',title=c['example'][0],formulas=DISPLAY.findall(text),derivations=[f'chapters/{slug}.html#derive-{k}' for k in keys],inline=placements))
    return dict(scope='正文小节及算例的展示公式；逐步推导、自测详解和交互图解在各自内容中解释，不重复递归登记。结构覆盖不等于科学证明。',chapters=len(CHAPTERS),units=sum(map(len,DERIVATIONS.values())),sections=rows)
