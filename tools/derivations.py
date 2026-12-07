"""Render collapsible derivations in the lesson flow and record their locations."""
import html
import re
from course.common import CHAPTERS,REFERENCES,PARTS
from course.derivations import DERIVATIONS,BINDINGS
from course.derivations.placement import INLINE_PLACEMENTS
from course.derivations.reuse import PRIOR_RESULTS,APPLICATIONS
from course.derivations.recall import APPLICATION_RESULTS
from course.derivations.details import DETAILS,GUIDES

esc=html.escape
DISPLAY=re.compile(r'\\\[(.*?)\\\]',re.S)
FORMULA_GROUP=re.compile(r'(?:\\\[.*?\\\]\s*)+',re.S)
PARAGRAPH=re.compile(r'<p\b[^>]*>.*?</p>',re.S)

def ordered_units(slug):
    """Follow the lesson order even when a later edit adds a new unit."""
    b=BINDINGS[slug]
    keys=dict.fromkeys(k for group in [*b['sections'],b['example']] for k in group)
    return [(key,DERIVATIONS[slug][key]) for key in keys]

def equation_block(equation,*,split_relations=False):
    """Put long, independent top-level relations on separate math lines."""
    parts=[];start=depth=environment=0
    if split_relations or len(equation)>100:
        for match in re.finditer(r'\\(?:begin|end)\{[^}]+\}|[{}]|,\s*\\(?:qquad|quad)\s*',equation):
            token=match.group()
            if token.startswith(r'\begin'):environment+=1
            elif token.startswith(r'\end'):environment-=1
            elif token=='{':depth+=1
            elif token=='}':depth-=1
            elif depth==environment==0:
                parts.append(equation[start:match.start()])
                start=match.end()
    if parts:
        parts.append(equation[start:])
        # Explicit row spacing also prevents a leading "[" on the next line
        # from being mistaken for the optional size argument of "\\".
        equation=r'\begin{gathered}'+r'\\[0.5em]'.join(parts)+r'\end{gathered}'
    return r'\['+equation+r'\]'

def prose(text,label=''):
    """Keep authored sentences intact, but avoid dense multi-sentence walls."""
    paragraphs=[];current=''
    for sentence in re.split(r'(?<=。)',text):
        if current and len(current)+len(sentence)>85:
            paragraphs.append(current);current=''
        current+=sentence
    if current:paragraphs.append(current)
    return ''.join('<p>'+(f'<strong class="derivation-basis">{esc(label)}</strong>' if i==0 and label else '')+esc(p)+'</p>' for i,p in enumerate(paragraphs))

def recalled(result,equation):
    """Repeat the actual input beside its use, without duplicating its proof."""
    assert result and equation
    return '<div class="derivation-recalled">'+prose(result,'本处直接使用的已证结论：')+equation_block(equation,split_relations=True)+'</div>'

def render_step(st,index,anchor):
    lines=st.get('lines',[])
    worked=''
    if lines:
        rows=[]
        for i,line in enumerate(lines):
            rows.append(f'<li class="calculation-line"><p class="calculation-why"><span class="calculation-number">细算 {i+1}</span>{esc(line["why"])}</p>'+equation_block(line['equation'])+f'<p class="calculation-meaning">{esc(line["then"])}</p></li>')
        worked='<ol class="derivation-working" aria-label="本步中间计算">'+''.join(rows)+'</ol>'
    result=('<p class="derivation-result-label">本步得到</p>' if lines else '')+equation_block(st['equation']) if st['equation'] else ''
    note=f'<aside class="derivation-note"><strong>容易混淆的地方</strong>{prose(st["note"])}</aside>' if st.get('note') else ''
    return f'<li class="derivation-step" id="{anchor}-step-{index+1}"><h4><span>第 {index+1} 步</span>{esc(st["title"])}</h4>'+prose(st['text'],'这一步做什么：' if lines else '依据与操作：')+worked+result+note+'</li>'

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
            item=dict(key=key,anchor=anchor,primary=primary,mode='full' if primary else 'reference')
            if primary:
                item['inputs']=PRIOR_RESULTS.get((self.slug,key),[])
            else:
                item['target']=f'{self.slug}/{key}'
                item['application']=APPLICATIONS[self.slug,section,key]
                item['recall']=APPLICATION_RESULTS[self.slug,section,key]
            items.append(item)
            self.seen.add(key)
        return where,items

    def result_link(self,target):
        chapter,unit=target.split('/')
        if self.prefix:return f'#{chapter}-derive-{unit}'
        if chapter==self.slug:return f'#derive-{unit}'
        return f'{self.root}chapters/{chapter}.html#derive-{unit}'

    def card(self,item):
        key=item['key'];d=DERIVATIONS[self.slug][key];anchor=item['anchor']
        attrs=f'class="derivation-card" id="{anchor}" data-derivation-unit="{key}" data-derivation-primary="{str(item["primary"]).lower()}" data-derivation-mode="{item["mode"]}"'
        if not item['primary']:
            target=self.result_link(item['target'])
            recap=item['recall']
            return f'<details {attrs} data-derivation-target="{esc(target)}"><summary><span class="derivation-kind">引用前文</span><strong>引用与代入：{esc(d["title"])}</strong></summary><div class="derivation-content">'+recalled(recap['result'],recap['equation'])+f'<p class="derivation-application"><strong>当前这一步：</strong>{esc(item["application"])}</p><p class="derivation-assumptions"><strong>沿用的前提：</strong>{esc(d["assumptions"])}</p><p><a class="derivation-source" href="{esc(target)}">查看上述结论的首次完整推导：{esc(d["title"])}</a></p></div></details>'
        inputs=[]
        titles={c['slug']:c['title'] for c in CHAPTERS}
        for inp in item['inputs']:
            chapter,unit=inp['target'].split('/')
            label=f'{titles[chapter]} · {DERIVATIONS[chapter][unit]["title"]}'
            inputs.append(f'<li data-prior-result="{esc(inp["target"])}"><a href="{esc(self.result_link(inp["target"]))}">{esc(label)}</a>'+recalled(inp['result'],inp['equation'])+f'<p><strong>本次怎样使用：</strong>{esc(inp["conditions"])}</p></li>')
        prior_html='<aside class="derivation-prior"><h4>使用前文结论</h4><ul>'+''.join(inputs)+'</ul></aside>' if inputs else ''
        outline='<nav class="derivation-outline" aria-label="推导步骤导航"><strong>先看推导路线</strong><ol>'+''.join(f'<li><a href="#{anchor}-step-{i+1}">{esc(st["title"])}</a></li>' for i,st in enumerate(d['steps']))+'</ol></nav>'
        reading=d.get('reading')
        guide=''
        if reading:
            symbols=''.join(r'<dt>\('+symbol+r'\)</dt><dd>'+esc(meaning)+'</dd>' for symbol,meaning in reading['symbols'])
            guide=f'<aside class="derivation-reading"><p><strong>这段要弄清什么：</strong>{esc(reading["goal"])}</p><h4>先认清本段符号</h4><dl class="derivation-symbols">{symbols}</dl></aside>'
        steps=''.join(render_step(st,i,anchor) for i,st in enumerate(d['steps']))
        refs=''.join(f'<li><a href="{REFERENCES[r][1]}" target="_blank" rel="noopener noreferrer">{esc(REFERENCES[r][0])}</a></li>' for r in d['refs'])
        deps=[]
        for dep in d['depends']:
            if dep in {p['target'] for p in item['inputs']}:continue
            chapter,unit=dep.split('/')
            dest=self.result_link(dep)
            deps.append(f'<a href="{dest}">{esc(DERIVATIONS[chapter][unit]["title"])}</a>')
        return f'<details {attrs}><summary><span class="derivation-kind">{esc(d["kind"])}</span><strong>推导与依据：{esc(d["title"])}</strong><span class="derivation-step-count">{len(d["steps"])} 步</span></summary><div class="derivation-content">{guide}{outline}<p class="derivation-assumptions"><strong>起点与条件：</strong>{esc(d["assumptions"])}</p>{prior_html}<div class="derivation-step-tools" hidden><button type="button" data-step-mode>逐步推演</button><button type="button" data-step-prev hidden>上一步</button><button type="button" data-step-next hidden>下一步</button><output aria-live="polite"></output></div><ol class="derivation-steps">{steps}</ol><aside class="derivation-check"><strong>怎样检查、何时适用</strong><p>{esc(d["checks"])}</p></aside>'+(f'<p class="derivation-dependencies"><strong>延伸与对照（可含后续章节）：</strong>{" · ".join(deps)}</p>' if deps else '')+(f'<div class="derivation-refs"><strong>本单元使用的定理与资料</strong><ul>{refs}</ul></div>' if refs else '')+'</div></details>'

    def explain(self,text,keys,section):
        result=[];start=0
        for end,kind,index,items in inline_plan(self.slug,section,text,keys):
            where,registered=self.register(section,kind,index,items)
            result.extend([text[start:end],f'<div class="derivation-inline" data-derivation-location="{where}" data-derivation-after="{kind}">',*(self.card(item) for item in registered),'</div>'])
            start=end
        result.append(text[start:])
        return ''.join(result)

def controls(prefix='',root='../'):
    return f'<aside class="derivation-toolbar" id="{prefix}derivations"><p>式子从哪里来：就地展开“推导与依据”，看定义、模型假设和当前运算；引用前文时先重列本处使用的公式，再说明条件与代入，可按需回看原证明。完整推导支持逐步推演，长公式可横向滑动。<a href="{root}derivations.html">全书推导索引</a></p><div class="derivation-controls" hidden><button type="button" data-derive-expand>展开本章全部推导</button><button type="button" data-derive-collapse>收起本章全部推导</button></div></aside>'

def index_page():
    groups=[f'<section class="derivation-guide"><h2>遇到长推导怎样读</h2><p>全部推导都有可直接跳转的步骤路线。{len({key[:2] for key in DETAILS})} 个核心单元进一步展开为 {sum(map(len,DETAILS.values()))} 行细算，每行依次说明为什么这样做、实际中间式与这一行的含义；{len(GUIDES)} 个单元提供本段目标和符号表。</p><p>先认清符号，再核对前文输入与近似条件。沿路线选择卡住的步骤，按“细算”逐行阅读，最后与“本步得到”核对。逐步模式下可直接点击路线跳到所需步骤；上下步按钮会跟随当前推导，手机和离线阅读也保留全部中间式。</p></section>']
    for part,(title,_) in enumerate(PARTS):
        chapters=[]
        for chapter in CHAPTERS:
            if chapter['part']!=part:continue
            slug=chapter['slug']
            units=''.join(f'<li><a href="chapters/{slug}.html#derive-{key}">{esc(d["title"])}</a><span>{esc(d["kind"])} · {len(d["steps"])} 步</span></li>' for key,d in ordered_units(slug))
            chapters.append(f'<article><h3><a href="chapters/{slug}.html">{esc(chapter["title"])}</a></h3><ul>{units}</ul></article>')
        groups.append(f'<section class="derivation-index-group"><h2>{esc(title)}</h2>{"".join(chapters)}</section>')
    count=sum(map(len,DERIVATIONS.values()))
    return f'''<div class="page-wrap narrow derivation-index"><p class="eyebrow">FROM ASSUMPTIONS TO RESULTS</p><h1>每一个结果，都有来路。</h1><p class="lead">36 章、{count} 个推导单元。从能量与概率的定义，到一维链、二维相变和拓扑不变量，沿着前提、中间运算和检验逐步阅读。</p><section class="derivation-guide"><h2>怎样判断自己真的看懂了</h2><ol><li>先遮住下一步，说出这里已知什么、准备求什么。</li><li>每个新式子都应能指出来源：定义、公设或明确的模型假设；前面已经证明的结论及其代入；当前写出的求和、积分、变分或代数运算。不能用一句“可得”跳过关键连接。</li><li>引用前文先检查条件和符号，再核对相邻两步、单位、正负号和归一化；无需把已经证明的部分从头重做。</li><li>推完后改变一个前提：边界、维数、温度、填充或对称性。判断结论是否仍成立，再用章节图解调参验证。</li></ol><div class="table-scroll"><table><caption>不同内容为什么需要不同的论证</caption><thead><tr><th>内容</th><th>需要交代的依据</th><th>阅读时问什么</th></tr></thead><tbody><tr><td>定义与公设</td><td>符号约定、量子统计或测量规则</td><td>这是出发点，还是由别的式子推出的？</td></tr><tr><td>模型与近似</td><td>保留自由度、小参数、截断项</td><td>删掉了什么，在哪个极限可控？</td></tr><tr><td>代数与积分</td><td>代入、求导、求和、对角化的中间式</td><td>我能自己补完相邻两步吗？</td></tr><tr><td>精确解与定理应用</td><td>定理条件、输入表达式、代入和极限</td><td>哪个数学结论被调用，何时不可使用？</td></tr><tr><td>数值与实验判断</td><td>观测定义、误差、尺寸和独立核对</td><td>这些数据足以支持多强的结论？</td></tr></tbody></table></div><p>高级单元会明确调用 Bethe 根方程、Toeplitz 行列式渐近等数学输入，并展开其在当前模型中的运算。这些单元属于定理应用，不冒称从初等微积分重证全部外部定理；原始论文与作者讲义放在相应单元末尾。</p><p>推导与依据直接放在相应公式组或结论之后，点击即可就地展开，再收起继续阅读。第一次出现展示完整推导；再次使用时先在本处重列直接调用的主要公式，再说明当前代入；保留首次证明链接，读者无需翻页即可继续。后续模型的完整推导同样先列出已证公式、适用条件和变量对应，再计算当前新增的部分。原证明无需重复展开。相关延伸阅读单独标注，不充当前提。折叠卡片支持逐步推演，不开脚本仍能阅读；整本阅读与打印保留同样的正文位置。</p></section>{"".join(groups)}<p><a href="reference.html#formulas">公式速查与精确推导入口</a> · <a href="docs/formula-origins.json">下载正文公式来源清单</a> · <a href="labs.html">结合交互图解继续学习</a></p></div>'''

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
    return dict(scope='正文小节及算例的展示公式；逐步推导、自测详解和交互图解在各自内容中解释，不重复递归登记。结构覆盖不等于科学证明。',chapters=len(CHAPTERS),units=sum(map(len,DERIVATIONS.values())),detailed_units=len({key[:2] for key in DETAILS}),calculation_lines=sum(map(len,DETAILS.values())),reading_guides=len(GUIDES),sections=rows)
