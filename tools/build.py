"""Generate an offline-first static textbook from the course sources."""
from pathlib import Path
import sys
import re
import json
import html
import struct
import csv
import math

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from course import foundations, lattices, electrons, collective, modern, practice, chains, lattice_models
from course.common import CHAPTERS, PARTS, REFERENCES
from course.supplements import GLOSSARY, SYMBOLS, FORMULAS, WEEKS
from course.explorations import INVESTIGATIONS, TASKS_BY_KEY, WORKSHOP_SECTIONS, SSH_ARCHIVE
from course.assessments import SOLUTIONS,quizzes_for
from tools.assessments import quiz_bank
from course.derivations import DERIVATIONS,BINDINGS
from course.derivations.reference import REFERENCE_TARGETS
from tools.derivations import InlineDerivations,controls,index_page,origin_inventory
from tools.visuals import illustrated_text,section_studies,reference_figures,textbook_gallery,gallery as visual_gallery,inventory as visual_inventory
from course.visuals import write_all as write_schematics

esc = html.escape
TOTAL=len(CHAPTERS)
EXERCISES=sum(len(c['exercises']) for c in CHAPTERS)
QUIZZES=sum(len(quizzes_for(c)) for c in CHAPTERS)
WORKED_ANSWERS=EXERCISES+QUIZZES
SIMULATIONS=json.loads((ROOT/'simulations/catalog.json').read_text(encoding='utf-8'))['cases']
SIM_CASES={c['key']:c for c in SIMULATIONS}

def investigation(key,root='',prefix='',heading='h3'):
    task=TASKS_BY_KEY[key]
    case=SIM_CASES[key]
    fields=[('问题',task['question']),('保持什么不变',task['controls']),
            ('运行前的预测',task['prediction']),('读取哪些数据',task['readout']),
            ('检查与判断',task['checks']),('继续探索',task['extension'])]
    paragraphs=''.join(f'<p><strong>{label}：</strong>{esc(value)}</p>' for label,value in fields)
    return f'<section class="parameter-task" id="{prefix}task-{key}"><p class="eyebrow">PARAMETER INVESTIGATION · 参数探究</p><{heading}>{esc(task["title"])}</{heading}>{paragraphs}<details class="reproduce"><summary>展开本任务命令与配置入口</summary><div><p>在仓库根目录执行，使用已安装的科学计算环境。不指定 run-name 时会创建新的探索归档。</p><pre><code>{esc(task["command"])}</code></pre><p><a href="{root}{case["config_source"]}">本模型默认配置</a> · <a href="{root}{case["readme"]}">参数与边界说明</a> · <a href="{root}chapters/{case["chapter"]}.html#simulation-{key}">回到模型与默认数值图</a> · <a href="{root}explore.html#commands">参数操作教程</a></p></div></details></section>'

def ssh_study(prefix=''):
    with (ROOT/SSH_ARCHIVE/'data/parameter_sweep_summary_metrics.csv').open(encoding='utf-8',newline='') as file:
        rows=list(csv.DictReader(file))
    first,last=rows[0],rows[-1]
    slope=math.log(float(last['min_abs_energy'])/float(first['min_abs_energy']))/(int(last['cells'])-int(first['cells']))
    table=''.join(f'<tr><td>{r["cells"]}</td><td>{float(r["min_abs_energy"]):.8f}</td><td>{2*float(r["min_abs_energy"]):.8f}</td><td>{float(r["max_edge_weight"]):.6f}</td></tr>' for r in rows)
    figure=SSH_ARCHIVE+'/figures/parameter_dependence_summary.png'
    width,height=struct.unpack('>II',(ROOT/figure).read_bytes()[16:24])
    return f'''<section id="{prefix}ssh-study" class="worked-example"><p class="eyebrow">A COMPLETED PARAMETER STUDY</p><h2>完整算例：SSH 两端之间的耦合怎样消失？</h2><p>第 28 章零能方程给出相邻胞的幅度比 −t₁/t₂。取 r=t₁/t₂=0.6、t₂=1、无交错势、开放边界，只改变胞数 N。半无限链的包络长度为 ξ=1/ln(1/r)≈{1/math.log(1/.6):.4f} 胞；当 N 远大于 ξ 时，两端重叠导致的近零能量预期约按 rᴺ 衰减。</p><pre><code>{esc(TASKS_BY_KEY['ssh_open']['command'])}</code></pre><p>这条命令会创建一个新探索归档。下面展示的是已经随项目保存的 <a href="{SSH_ARCHIVE}/sweep_manifest.json">20261202_ssh_finite_size_scan 运行清单</a>及其真实数据；网页表格直接由该归档 CSV 生成。</p><div class="table-scroll"><table><thead><tr><th>胞数 N</th><th>min_abs_energy / t₂</th><th>两态劈裂 ≈2|E| / t₂</th><th>max_edge_weight</th></tr></thead><tbody>{table}</tbody></table></div><figure class="simulation-figure"><a href="{figure[:-4]}.svg"><img src="{figure}" width="{width}" height="{height}" loading="lazy" alt="SSH 链长扫描的实际汇总图：端部权重趋稳，近零能量随胞数下降"></a><figcaption>上图是所选端部轨道上的最大权重，下图是最小绝对单粒子能量。比较衰减率时再取对数；汇总图采用线性能量坐标。<a href="{figure[:-4]}.svg">打开矢量图</a> · <a href="{SSH_ARCHIVE}/data/parameter_sweep_summary_metrics.csv">下载原始汇总 CSV</a></figcaption></figure><p>用首末两个点估计 ln|E| 对 N 的斜率，得到 {slope:.5f}，接近 ln(0.6)={math.log(.6):.5f}。这支持本参数区间内有限链端态杂化的指数衰减图像；三个链长并未精确测定整个相区的尺度律。端部权重趋近约 0.64，说明近零态仍主要位于选定端部轨道。</p><p>单粒子近零能级成 ±E 对，所以这两个能级的间距约为 2|E|。min_abs_energy 本身不是这一间距，也不是无限链的体带隙。本例无限链两带间隙为 2|t₂−t₁|=0.8，与趋于零的端态尺度不同。</p><p>复现其中一个点，可直接重放保存的配置。以下不指定归档名，会另建新目录：</p><pre><code>python simulations/run.py --model ssh --config {SSH_ARCHIVE}/points/point_0000/effective_config.json</code></pre><p>最后试着把 staggered 设为非零，先写下手征对称性发生什么，再比较同样三个链长；不要预设近零能量还必须按上述方式趋零。</p></section>'''

def exploration_content(book=False):
    prefix='book-explore-' if book else ''
    heading='h2' if book else 'h1'
    nav='' if book else '<nav class="anchor-nav" aria-label="参数探索目录"><a href="#question">探索步骤</a><a href="#commands">配置与命令</a><a href="#outputs">读取结果</a><a href="#ssh-study">SSH 完整算例</a><a href="#investigations">14 项模型任务</a></nav>'
    sections=''.join(f'<section id="{prefix}{key}"><h2>{title}</h2>{body}</section>' for key,title,body in WORKSHOP_SECTIONS)
    tasks='' if book else '<section id="investigations"><h2>把方法用到 14 个模型</h2><p>以下任务也放在各自章节的数值图之后。先读相应模型，再展开命令；预测需要你用实际运行检验。</p>'+''.join(investigation(t['key'],prefix='explore-') for t in INVESTIGATIONS)+'</section>'
    return f'<header><p class="eyebrow">FROM A PLOT TO A PHYSICS QUESTION</p><{heading}>参数探索：从改数值到理解物理</{heading}><p class="lead">把预测、配置、原始数据和收敛检查连成一次完整的模型实验。先跟做 SSH，再完成自己感兴趣的模型。</p></header>{nav}{sections}{ssh_study(prefix)}{tasks}'

def explore_page():
    return '<div class="page-wrap narrow exploration-page">'+exploration_content()+'</div>'

def simulation_figure(case,filename,root):
    width,height=struct.unpack('>II',(ROOT/filename).read_bytes()[16:24])
    vector=filename[:-4]+'.svg'
    loading='eager' if not root else 'lazy'
    caption=case['reading']
    if 'snapshots' in filename:caption='从左到右分别为低温、无限体系临界参考温度附近、高温的一个平衡后构型。颜色为 ±1 自旋；单张图只展示一个样本，不代替统计平均。'
    if 'xy_anisotropy' in filename:caption='左图比较 XX 极限与 XY 配对各向异性产生的准粒子色散；右图实线为开放链 BdG 基态能量，圆点为独立的八点自旋对角化，二者重合是映射的数值检查。'
    return f'<figure class="simulation-figure"><a href="{root}{vector}" target="_blank" rel="noopener" aria-label="放大查看{esc(case["title"],quote=True)}"><img src="{root}{filename}" width="{width}" height="{height}" loading="{loading}" alt="{esc(case["title"],quote=True)}的数值图；解释见下方读图说明"></a><figcaption><strong>看图：</strong>{esc(caption)} <a href="{root}{vector}" target="_blank" rel="noopener">打开矢量原图</a></figcaption></figure>'

def simulation_cards(keys,root,prefix=''):
    cards=[]
    for key in keys:
        case=SIM_CASES[key]
        figures=''.join(simulation_figure(case,p,root) for p in case['figures'] if p.endswith('.png'))
        data=''.join(f'<li><a href="{root}{p}" download>{esc(Path(p).name)}</a></li>' for p in case['data'])
        command=esc(case['command'])
        cards.append(f'<section class="simulation-case" id="{prefix}simulation-{key}"><p class="eyebrow">REPRODUCIBLE NUMERICAL EXAMPLE</p><h2>{case["title"]}</h2><dl class="simulation-facts"><dt>方法</dt><dd>{esc(case["method"])}</dd><dt>参数</dt><dd>{esc(case["parameters"])}</dd></dl>{figures}<aside class="simulation-limit"><strong>结果应怎样使用</strong><p>{esc(case["limits"])}</p></aside><details class="reproduce"><summary>复现这个实例与下载数据</summary><div><p>在仓库根目录运行。图像与数据已随教程保存，阅读无需安装科学计算环境。</p><pre><code>python -m pip install -r simulations/requirements.txt\n{command}\npython simulations/validate.py --case {key}</code></pre><p><a href="{root}{case["source"]}">本模型仿真与绘图</a> · <a href="{root}{case["model_source"]}">模型定义</a> · <a href="{root}{case["validation_source"]}">本模型验证</a> · <a href="{root}{case["readme"]}">本模型 README</a> · <a href="{root}{case["config_source"]}">默认参数</a> · <a href="{root}{case["effective_config"]}">本次有效参数</a> · <a href="{root}{case["manifest"]}">运行清单</a> · <a href="{root}simulations/validation.json">已运行的验证结果</a></p><ul class="data-downloads">{data}</ul></div></details></section>')
        cards.append(investigation(key,root,prefix))
    return ''.join(cards)

def models_page():
    topics=[]
    for part,title in [(6,'一维模型专题'),(7,'二维模型专题')]:
        rows=''.join(f'<li><a href="chapters/{c["slug"]}.html"><span>{i:02}</span><strong>{c["title"]}</strong></a><p>{esc(c["intro"])}</p></li>' for i,c in enumerate(CHAPTERS) if c['part']==part)
        topics.append(f'<section><h2>{title}</h2><ol class="model-topic-list">{rows}</ol></section>')
    gallery=[]
    for case in SIMULATIONS:
        image=next(p for p in case['figures'] if p.endswith('.png'))
        gallery.append(f'<article class="model-gallery-card"><a href="chapters/{case["chapter"]}.html#simulation-{case["key"]}"><img src="{image}" loading="lazy" alt="{esc(case["title"],quote=True)}的教学数值图"><h3>{case["title"]}</h3></a><p>{esc(case["method"])}</p><a class="quiet-link" href="chapters/{case["chapter"]}.html#simulation-{case["key"]}">阅读模型、图像与复现步骤</a></article>')
    figures=sum(p.endswith('.png') for c in SIMULATIONS for p in c['figures'])
    return f'<div class="page-wrap models-page"><p class="eyebrow">CLASSIC LATTICE MODELS, COMPUTED</p><h1>从模型到数值，<br>把一维与二维学扎实。</h1><p class="lead">新增 11 个专题，配合 {len(SIMULATIONS)} 个实际运行的数值实例、{figures} 组 PNG 与 SVG 图像，以及逐例原始数据。所有图都注明参数、方法和限制。</p><nav class="anchor-nav" aria-label="模型专题目录"><a href="#model-topics">按模型学习</a><a href="#numerical-gallery">浏览仿真图像</a><a href="#reproducibility">复现与验证</a><a href="explore.html">参数探索教程</a></nav><section class="model-overview-note"><h2>读图前先问三件事</h2><p>这是单粒子谱还是多体谱？边界、尺寸和守恒扇区是什么？图中的曲线是解析结果、确定性数值，还是带采样误差的 Monte Carlo？每一例都把这些信息写在图旁边。</p><p>二维 Ising 是热平衡采样；XY 涡旋图是指定相位构型的能量与绕行计算。两者回答的问题不同。</p><p>看懂默认图之后，进入<a href="explore.html">参数探索教程</a>：跟做已经运行的 SSH 链长算例，再选择 14 项逐模型任务。每项任务也附在相应章节的数值图后，包含控制变量、预测、命令、数据列和检查方法。</p></section><div class="model-topic-grid" id="model-topics">{"".join(topics)}</div><section id="numerical-gallery"><div class="section-heading"><div><p class="eyebrow">THE NUMERICAL GALLERY</p><h2>{len(SIMULATIONS)} 个可重跑的实例</h2></div></div><div class="model-gallery">{"".join(gallery)}</div></section><section id="reproducibility"><h2>从一行命令开始复现</h2><p>安装环境仅供重跑，离线阅读直接使用随附图像即可。所有能量采用 J 或 t 为单位，并在各例中明确；没有真实材料拟合或 QPU 任务。</p><pre><code>python -m pip install -r simulations/requirements.txt\npython simulations/run.py\npython simulations/validate.py\nnpm run build</code></pre><p>只重跑一例可用 <code>python simulations/run.py --model ssh</code>。用 <code>--set cells=16</code> 覆盖参数，或用 <code>--sweep staggered=[0,0.2,0.4]</code> 扫描；每个点保存完整有效配置。每个模型有独立的代码、README 与 results/；结果按日期和内容归档，元数据与随机种子随数据一起保留。</p><p><a href="simulations/catalog.json">全部实例与输出目录</a> · <a href="simulations/validation.json">模型与输出的独立检查记录</a> · <a href="simulations/README.md">详细复现说明</a></p><p>参数扫描实例：<a href="simulations/ssh/configs/README.md">SSH 链长扫描配置与命令</a> · <a href="simulations/ssh/results/20261202_ssh_finite_size_scan/figures/parameter_dependence_summary.png">查看端态混合尺度随链长变化的图像</a>。</p><p>本次结果用于教学。有限尺寸、有限温区和有限采样的限制由各例说明，不从一幅图推断未经计算的热力学结论。</p></section></div>'

def plain(value):
    return html.unescape(re.sub(r"<[^>]*>", " ", value))

def sidebar(root, current):
    groups = []
    for part, (title, _) in enumerate(PARTS):
        links = ''.join(f'<a class="chapter-link {"active" if current==c["slug"] else ""}" href="{root}chapters/{c["slug"]}.html" data-progress="{c["slug"]}" {"aria-current=page" if current==c["slug"] else ""}><span class="chapter-number">{i:02}</span><span>{c["title"]}</span><span class="completion" aria-hidden="true"></span></a>' for i,c in enumerate(CHAPTERS) if c['part']==part)
        groups.append(f'<div class="nav-group"><p>{title}</p>{links}</div>')
    return f'<aside class="sidebar" id="sidebar" aria-label="课程目录"><a class="sidebar-title" href="{root}index.html">课程目录 <span>{TOTAL} 章</span></a><div class="progress-box"><div><span>我的学习进度</span><strong id="progress-label">0 / {TOTAL}</strong></div><progress id="course-progress" value="0" max="{TOTAL}">0 / {TOTAL}</progress></div>{"".join(groups)}<div class="sidebar-bottom"><a href="{root}models.html">经典模型与数值图像</a><a href="{root}explore.html">参数探索与逐模型任务</a><a href="{root}derivations.html">公式与结论的推导索引</a><a href="{root}resources.html">延伸阅读</a><a href="{root}book.html">整本阅读 / 导出 PDF</a><button class="text-button" id="reset-progress" type="button">重置学习记录</button></div></aside>'

def layout(title, description, body, root='', current=''):
    page=f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{esc(description, quote=True)}"><meta name="color-scheme" content="light dark"><title>{esc(title)} · 凝聚态物理入门</title><link rel="icon" type="image/svg+xml" href="{root}assets/favicon.svg"><link rel="stylesheet" href="{root}assets/vendor/katex/katex.min.css"><link rel="stylesheet" href="{root}assets/style.css"><link rel="stylesheet" href="{root}assets/derivations/style.css"><script src="{root}assets/derivations/controller.js" defer></script><script src="{root}assets/search-index.js" defer></script><script src="{root}assets/models.js" defer></script><script src="{root}assets/app.js" defer></script></head>
<body data-root="{root}" data-page="{current}"><a class="skip-link" href="#content">跳到正文</a><header class="topbar"><button class="icon-button menu-toggle" id="menu-toggle" aria-label="打开课程目录" aria-expanded="false" aria-controls="sidebar">☰</button><a class="brand" href="{root}index.html"><span class="brand-mark" aria-hidden="true">◈</span><span>凝聚态物理<span class="brand-sub">THEORY PRIMER</span></span></a><nav class="topnav" aria-label="学习工具"><a href="{root}roadmap.html">学习路线</a><a href="{root}models.html">模型与仿真</a><a href="{root}labs.html">交互实验</a><a href="{root}reference.html">概念速查</a></nav><div class="top-actions"><button id="search-open" class="search-open" aria-label="搜索课程"><span>搜索课程</span><kbd>Ctrl K</kbd></button><button id="theme-toggle" class="icon-button" aria-label="切换深色模式" title="切换深色模式">◐</button></div></header>
<div class="sidebar-shade" id="sidebar-shade"></div>{sidebar(root,current)}<div class="main-shell"><main id="content" tabindex="-1">{body}</main><footer class="footer"><span>凝聚态物理理论入门 · 从直觉走向模型</span><span>离线可读 · 本机进度 · 无账户</span><a href="{root}resources.html#about">关于内容与引用</a></footer></div>
<dialog id="search-dialog" aria-labelledby="search-title"><div class="search-head"><label id="search-title" for="search-input">搜索章节、概念与公式</label><button id="search-close" class="icon-button" aria-label="关闭搜索">×</button></div><input id="search-input" type="search" placeholder="试试：费米面、声子、Hubbard…" autocomplete="off"><p class="search-hint">支持中文与常用英文术语，按 Esc 关闭</p><div id="search-results" aria-live="polite"></div></dialog><noscript><p class="noscript">JavaScript 已关闭。正文、公式、目录与练习解答仍可阅读；搜索、交互图和学习记录需要启用 JavaScript。</p></noscript></body></html>'''

    teaching_assets=f'<link rel="stylesheet" href="{root}assets/teaching/style.css"><script src="{root}assets/teaching/models.js" defer></script><script src="{root}assets/teaching/render.js" defer></script><script src="{root}assets/teaching/controller.js" defer></script>'
    visual_assets=f'<link rel="stylesheet" href="{root}assets/visuals/style.css"><script src="{root}assets/visuals/controller.js" defer></script>'
    return page.replace('</head>',teaching_assets+visual_assets+f'<link rel="stylesheet" href="{root}assets/assessments/style.css"></head>')

def chapter_body(c, number, book=False):
    slug=c['slug']
    prefix=slug+'-' if book else ''
    solutions=SOLUTIONS[slug]
    bindings=BINDINGS[slug]
    inline=InlineDerivations(slug,prefix,'' if book else '../')
    sections=[]
    root='' if book else '../'
    for i,(title,text) in enumerate(c['sections']):
        explained=inline.explain(text,bindings['sections'][i],i)
        illustrated=illustrated_text(slug,i,explained,prefix,root)
        sections.append(f'<section id="{prefix}section-{i}"><h2>{esc(title)}</h2>{illustrated}{reference_figures(slug,i,prefix,root)}{section_studies(slug,i,prefix,root)}</section>')
    sections=''.join(sections)
    derivations=controls(prefix,'' if book else '../')
    example=inline.explain(c['example'][1],bindings['example'],'example')
    goals=''.join(f'<li>{esc(g)}</li>' for g in c['goals'])
    problems=''.join(f'<div class="exercise"><h3>练习 {j+1} · {esc(q)}</h3><details><summary>一点提示</summary><p>{esc(h)}</p></details><details class="answer"><summary>展开详细解答：思路、推导与检查</summary><p class="solution-conclusion">结论：{esc(a)}</p>{solutions["exercises"][j]}<p class="solution-visual-link"><a href="#{prefix}selftest">结合本章自测图解继续探索</a></p></details></div>' for j,(q,h,a) in enumerate(c['exercises']))
    refs=''.join(f'<li><a href="{REFERENCES[r][1]}" target="_blank" rel="noopener noreferrer">{esc(REFERENCES[r][0])}</a></li>' for r in c['refs'])
    lab=f'<a class="lab-link" href="{"" if book else "../"}labs.html#{c["lab"]}"><span class="lab-symbol" aria-hidden="true">⌁</span><span><strong>动手看一看</strong><br>打开本章相关的交互实验</span></a>' if c.get('lab') else ''
    quiz=quiz_bank(c,prefix,book)
    numerical=simulation_cards(c.get('simulations',[]),'' if book else '../',prefix)
    if slug in ("00-orientation","22-numerics","24-projects"):
        sections+=f'<p class="exploration-link"><a href="{"" if book else "../"}explore.html">进入参数探索教程：SSH 完整算例与 14 项逐模型任务 →</a></p>'
    prerequisites=f'<div class="prereq"><strong>先备知识</strong><span>{esc(c["prereq"])}</span></div>'
    heading='h2' if book else 'h1'
    return f'''<header class="lesson-header"><p class="eyebrow">{PARTS[c['part']][0]} / 第 {number:02} 章</p><{heading}>{c['title']}</{heading}><p class="lead">{c['intro']}</p><div class="lesson-meta"><span>概念 · 推导 · 算例</span><span>{len(c['exercises'])} 道练习 + {len(quizzes_for(c))} 道选择题</span></div></header>{prerequisites}<div class="learning-goals"><h2>本章你将学会</h2><ul>{goals}</ul></div>{derivations}{sections}<section class="worked-example" id="{prefix}example"><p class="eyebrow">WORKED EXAMPLE · 算一遍</p><h2>{c['example'][0]}</h2>{example}</section>{lab}{numerical}<section class="pitfalls" id="{prefix}pitfalls"><h2>常见误区</h2><ul>{''.join('<li>'+esc(p)+'</li>' for p in c['pitfalls'])}</ul></section><section id="{prefix}exercises"><h2>停下来，自己做</h2><p class="muted">先独立推理，再展开提示与解答。</p>{problems}</section>{quiz}<aside class="takeaway"><strong>带走这一句</strong><p>{c['takeaway']}</p><a href="#{prefix}section-0">回看正文中的推导</a></aside><section class="chapter-refs" id="{prefix}reading"><h2>继续读什么</h2><p>下面是拓展与核对用的原始课程资料，不是正文的逐句来源。</p><ul>{refs}</ul></section>'''

def home():
    lattice='<svg viewBox="0 0 420 340" role="img" aria-labelledby="lattice-title"><title id="lattice-title">方格布拉菲格子：相邻基矢与一个高亮原胞</title><defs><pattern id="grid" x="42" y="42" width="84" height="84" patternUnits="userSpaceOnUse"><path d="M84 0H0V84" fill="none" stroke="currentColor" opacity=".12"/></pattern></defs><rect x="20" y="20" width="378" height="294" fill="url(#grid)"/>'
    for x in range(42,379,84):
        for y in range(42,295,84):
            lattice+=f'<circle cx="{x}" cy="{y}" r="5" fill="currentColor" opacity="{.85 if 126<=x<=210 and 126<=y<=210 else .22}"/>'
    lattice+='<path d="M126 210H210V126H126Z" stroke="#d84b32" stroke-width="2" fill="#d84b32" fill-opacity=".08"/><path d="M126 210H210M126 210V126" stroke="#d84b32" stroke-width="2.5"/><circle cx="126" cy="210" r="7" fill="#d84b32"/><text x="224" y="217" fill="currentColor" font-size="16">a₁</text><text x="115" y="110" fill="currentColor" font-size="16">a₂</text><text x="40" y="332" fill="currentColor" opacity=".6" font-size="14">周期 · 对称 · 集体行为</text></svg>'
    groups=[]
    for part,(name,desc) in enumerate(PARTS):
        rows=''.join(f'<a class="course-row" href="chapters/{c["slug"]}.html" data-progress="{c["slug"]}"><span class="row-number">{i:02}</span><span><strong>{c["title"]}</strong><small>{esc(c["goals"][0])}</small></span><span class="completion" aria-hidden="true"></span></a>' for i,c in enumerate(CHAPTERS) if c['part']==part)
        groups.append(f'<section class="course-part"><header><span class="part-label">阶段 {part+1}</span><h3>{name}</h3><p>{desc}</p></header>{rows}</section>')
    return f'''<div class="page-wrap home"><section class="hero"><div class="hero-copy"><p class="eyebrow">A FIRST COURSE IN CONDENSED MATTER</p><h1>从一个原子，<br>到一个世界<span class="accent">。</span></h1><p class="hero-subtitle">凝聚态物理理论入门</p><p class="hero-description">为什么金属导电，晶体有声，物质会超导？<br>沿着结构、能谱与集体行为，建立你的第一张物理地图。</p><div class="hero-actions"><a class="button" id="continue-reading" href="chapters/00-orientation.html">开始第一章</a><a class="quiet-link" href="roadmap.html">找到适合你的路线</a></div></div><div class="hero-visual">{lattice}<span class="visual-caption">从平移对称性，发现复杂中的简单。</span></div></section><div class="course-stats"><div><strong>{TOTAL}</strong><span>循序渐进的章节</span></div><div><strong>{WORKED_ANSWERS}</strong><span>有详解的练习与选择题</span></div><div><strong>{6+len(SOLUTIONS)}</strong><span>交互实验与章节图解</span></div><div><strong>{len(SIMULATIONS)}</strong><span>可复现的数值实例</span></div></div><section class="entry-note"><div><p class="eyebrow">写给第一次接触凝聚态的你</p><h2>从直觉出发，<br>把公式变成理解。</h2></div><p>只需基本微积分和代数即可开始。数学、量子与统计基础会逐步补齐；每章都说明模型假设，配合推导和算例。前半部建立本科主干，后半部打开多体与现代主题的入口。<a href="chapters/00-orientation.html">先读使用说明</a></p></section><section id="curriculum"><div class="section-heading"><div><p class="eyebrow">THE CURRICULUM</p><h2>一条连贯的学习主线</h2></div><a href="book.html">整本连续阅读</a></div><div class="course-grid">{''.join(groups)}</div></section><section class="lab-teaser"><div><p class="eyebrow">LESS READING, MORE EXPLORING</p><h2>让一个参数改变，<br>看看物理怎样回应。</h2><p>拖动跃迁强度，看能带展宽；改变二聚化，看 SSH 能隙闭合。所有图都来自本教程写明的模型。</p><a class="button" href="labs.html">进入交互实验</a></div><div class="mini-wave" aria-hidden="true"><svg viewBox="0 0 400 170"><path d="M0 85H400" stroke="currentColor" opacity=".15"/><path d="M0 85 Q50 -20 100 85 T200 85 T300 85 T400 85" fill="none" stroke="currentColor" stroke-width="3"/><path d="M0 85 Q100 -40 200 85 T400 85" fill="none" stroke="#d84b32" stroke-width="3"/></svg><span>同一个模型，不同的尺度。</span></div></section><div class="home-bottom"><a href="derivations.html"><strong>公式与结论怎么来</strong><span>36 章逐步推导，说明假设、运算和适用范围</span></a><a href="explore.html"><strong>从参数到物理结论</strong><span>SSH 完整算例、配置与扫描、14 项模型探究</span></a><a href="models.html"><strong>经典格点模型与数值图像</strong><span>11 个新专题，模型、图像、数据和复现步骤</span></a><a href="reference.html"><strong>概念与公式速查</strong><span>中英术语、常用符号、公式及适用条件</span></a><a href="resources.html"><strong>继续深入</strong><span>作者讲义与大学开放课程</span></a></div></div>'''

def roadmap():
    rows=''.join(f'<tr><td>第 {w} 周</td><td>{t}</td><td>{c}</td><td>{goal}</td></tr>' for w,t,c,goal in WEEKS)
    return f'''<div class="page-wrap narrow"><p class="eyebrow">YOUR LEARNING PATH</p><h1>学习路线</h1><p class="lead">按基础选起点，按理解调速度。前 25 章按 12 周安排；新增一维、二维专题可再用 6—8 周。建议按理解调整，不是完成期限。</p><div class="route-options"><section><h2>第一次系统学习</h2><p>从第 00 章顺序读。每周建议 5—8 小时：约一半用来读和推导，另一半做练习与交互实验。遇到生疏的微积分，先完成基础章节并补相关运算。</p></section><section><h2>已经学过量子与统计</h2><p>做第 01—03 章自测后可从晶体结构开始。仍建议核对符号、傅里叶约定、态密度简并和化学势的定义。</p></section><section><h2>希望进入现代主题</h2><p>先确保第 08—10、13—16 章的模型能独立复述。第 18—22 章是入口，需配合延伸讲义继续学习，不能替代完整多体和场论课程。</p></section></div><h2>12 周建议计划</h2><div class="table-scroll"><table><thead><tr><th>时间</th><th>主题</th><th>章节</th><th>本周验收</th></tr></thead><tbody>{rows}</tbody></table></div><h2>经典模型专题续学</h2><p>先读 <a href="models.html">模型与数值仿真目录</a>。一维路线：转移矩阵 → 横场 Ising → XXZ → SSH / Kitaev → Hubbard；二维路线：方格 → 蜂窝 → Ising 采样 → XY 涡旋 → QWZ / Haldane。每一例先重做一个解析极限，再运行脚本、改变尺寸或网格并解释图像。</p><p>先用<a href="explore.html">参数探索教程</a>完成 SSH 示例，再按下面的顺序选做任务；6—8 周是建议节奏，无需在一周内完成所有模型。</p><div class="table-scroll"><table><thead><tr><th>建议时间</th><th>任务组</th><th>交付与判断</th></tr></thead><tbody><tr><td>第 1—2 周</td><td>一维 Ising、TFIM、XXZ、XY</td><td>比较外场、尺寸与各向异性；交代算符和守恒扇区</td></tr><tr><td>第 3—4 周</td><td>SSH、Anderson、Kitaev、Hubbard</td><td>区分端态重叠、局域长度、体隙和壳层间隔；保留有效配置</td></tr><tr><td>第 5 周</td><td>方格与蜂窝</td><td>完成一次 k 网格收敛或质量开隙检查；标明态数与能量单位</td></tr><tr><td>第 6 周</td><td>二维 Ising 与 XY</td><td>分清采样误差与指定构型；检查自相关或 ln L 拟合窗口</td></tr><tr><td>第 7—8 周</td><td>QWZ 与 Haldane</td><td>比较有隙相区、闭隙行与多个 Berry 网格；注明 Chern 符号约定</td></tr></tbody></table></div><h2>概念依赖地图</h2><div class="dependency-map"><div>向量与傅里叶</div><span>支撑</span><div>晶格 · 倒空间 · 声子</div><span>连接</span><div>量子与统计 → 费米面 · 能带 · 输运</div><span>扩展</span><div>二次量子化 · 相互作用 · 对称性</div><span>走向</span><div>磁性 · 超导 · 响应 · 拓扑 · 低维</div></div><h2>每章固定做四件事</h2><ol><li>读完直觉后，自己画一幅示意图。</li><li>独立重做一条关键推导，检查单位和极限。</li><li>做三道练习与三道选择题，再核对提示、公式与逐项解答。</li><li>用自己的话说出模型假设与一个不适用的情形，再标记已学。</li></ol><p><a class="button" href="chapters/00-orientation.html">开始学习</a></p></div>'''

def reference():
    glossary=''.join(f'<div class="glossary-item" data-terms="{esc(term+" "+en,quote=True)}"><dt>{esc(term)}<span>{esc(en)}</span></dt><dd>{esc(text)} <a href="chapters/{slug}.html">回到相关章节</a></dd></div>' for term,en,text,slug in GLOSSARY)
    symbols=''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a,b,c in SYMBOLS)
    formulas=''.join(f'<section class="formula-item"><h3>{t}</h3>\\[{f}\\]<p>{esc(note)} <a href="chapters/{slug}.html#derive-{REFERENCE_TARGETS[t]}">查看逐步推导</a></p></section>' for t,f,note,slug in FORMULAS)
    return f'''<div class="page-wrap narrow"><p class="eyebrow">A WORKING PHYSICS DICTIONARY</p><h1>概念与公式速查</h1><p class="lead">忘记一个词很正常。重要的是重新找到它的定义、单位与适用条件。</p><nav class="anchor-nav" aria-label="速查分类"><a href="#glossary">中英术语</a><a href="#symbols">符号与单位</a><a href="#formulas">常用公式</a></nav><section id="glossary"><h2>中英术语 · {len(GLOSSARY)} 个概念</h2><label for="glossary-filter" class="field-label">筛选术语</label><input id="glossary-filter" type="search" placeholder="输入中文或英文，如 effective mass"><p id="glossary-count" class="muted" aria-live="polite">共 {len(GLOSSARY)} 个术语</p><dl class="glossary">{glossary}</dl></section><section id="symbols"><h2>符号、常数与单位</h2><p>1 eV=1.602 176 634×10⁻¹⁹ J；1 nm=10⁻⁹ m；1 Å=10⁻¹⁰ m。不同章节复用的字母须按上下文辨认。</p><div class="table-scroll"><table><thead><tr><th>符号</th><th>含义</th><th>单位或约定</th></tr></thead><tbody>{symbols}</tbody></table></div></section><section id="formulas"><h2>公式不是孤立的答案</h2><p>本表便于查阅；每一项都应连同适用条件使用。链接直达对应的逐步计算；也可浏览<a href="derivations.html">全书推导索引</a>。</p>{formulas}</section></div>'''

def resources():
    refs=''.join(f'<li><h3><a href="{url}" target="_blank" rel="noopener noreferrer">{esc(title)}</a></h3><p>{note}</p></li>' for title,url,note in REFERENCES.values())
    return f'''<div class="page-wrap narrow"><p class="eyebrow">READ FURTHER, WITH A PURPOSE</p><h1>延伸阅读与内容说明</h1><p class="lead">先把一个模型算清楚，再读更完整的推导。下面优先提供作者与教学机构的原始材料。</p><h2>开放讲义与课程</h2><ul class="resource-list">{refs}</ul><h2>怎么选下一份资料</h2><p>若基础运算不熟，先补量子和统计，选择 Tong 的统计物理与固体讲义。读完主干后，再按兴趣进入 MIT 8.511、统计场论或拓扑课程。MIT 8.333、8.511 等是研究生课程，不要求初学者立即完整跟上。</p><section id="about"><h2>关于这份教程</h2><p>这是一份中文自学教程，以标准凝聚态模型为基础重新组织和撰写。正文、算例、习题与手工绘制的示意图为本项目内容；没有搬运参考讲义全文或原图。外部资料用于延伸与核对，链接不表示作者对本教程的审核或背书。外部页面需联网，本地教程与公式无需联网。</p><p>内容范围以晶体电子、声子、自旋和若干现代主题为主。它提供本科核心主线和部分研究生入口，不是所有凝聚态分支的百科全书。交互图是明确假设下的模型演示，所有演示参数均不代表指定材料的实验测量。</p><p>参考链接补充核对日期：2026 年 12 月 3 日。正文未使用实时材料参数；常数近似值的有效位数随算例精度给出。</p><h2>离线、隐私与维护</h2><p>无需账号，无统计追踪，无后端请求。学习完成状态与主题偏好尽可能存于本机浏览器；浏览器禁用存储时仍可阅读。清理浏览器数据会清除进度，不同浏览器的进度不共享。双击 HTML 可以阅读；若希望各页面进度保持稳定，建议通过 README 中的本地 HTTP 服务打开。</p><p>课程源文件位于 course/，页面由构建脚本生成。KaTeX 排版库与字体按其 MIT 许可证随附，详见 assets/vendor/katex/LICENSE。修改和重建方法见项目 README。</p></section><p><a href="index.html">回到课程首页</a></p></div>'''

def lab_widget(kind,title,desc,controls,note,extra=''):
    inputs=''.join(f'<label for="{kind}-{key}"><span>{label} <output id="{kind}-{key}-value" for="{kind}-{key}">{value}</output></span><input id="{kind}-{key}" data-param="{key}" type="range" min="{lo}" max="{hi}" step="{step}" value="{value}"></label>' for key,label,lo,hi,step,value in controls)
    return f'<section class="lab-panel" id="{kind}" data-lab="{kind}"><div class="lab-intro"><p class="eyebrow">MODEL EXPLORER</p><h2>{title}</h2><p>{desc}</p></div><div class="lab-controls">{inputs}<button type="button" class="text-button lab-reset">恢复初值</button></div><div class="plot-wrap"><svg class="lab-plot" viewBox="0 0 700 340" role="img" aria-label="{title}的模型曲线"><text x="60" y="100">启用 JavaScript 后显示可交互曲线。</text></svg>{extra}</div><p class="lab-readout" aria-live="polite"></p><p class="model-note"><strong>模型与边界：</strong>{note}</p></section>'

def chapter_explorers():
    links=''.join(f'<li><a href="chapters/{c["slug"]}.html#selftest"><span>第 {i:02} 章</span><strong>{esc(c["title"])}</strong></a></li>' for i,c in enumerate(CHAPTERS))
    return f'<section id="chapter-explorers"><h2>36 组章节自测图解</h2><p>每章自测都有可直接展开的详细解答与交互图解。先作答或写下预测，再调参数，对照曲线、公式和读数；答错后会自动展开完整推导与逐项解释。默认图表已写入页面，关闭脚本仍可阅读。</p><ul class="chapter-explorer-list">{links}</ul></section>'

def labs():
    widgets=[
        lab_widget('band','紧束缚能带：改变跃迁，改变带宽','观察 E(k)=ε₀−2t cos(ka)。横轴 ka，纵轴 E，能量统一使用 eV。',[('t','跃迁 t / eV',0.1,2,0.05,1),('offset','在位能 ε₀ / eV',-2,2,0.1,0)],'一维、每胞单轨道、最近邻正跃迁；不包含相互作用与散射。<a href="chapters/10-tight-binding.html">读相关章节</a>'),
        lab_widget('phonon','声子色散：质量与弹性谁更重要','观察 ω=2√(K/M)|sin(ka/2)|，这里全部使用无量纲 K、M、ω。',[('K','相对弹簧常数 K',0.2,4,0.1,1),('M','相对质量 M',0.2,4,0.1,1)],'一维单原子最近邻谐链；a=1。图中零点为整体平移。<a href="chapters/06-vibrations.html">读相关章节</a>'),
        lab_widget('fermi','费米分布：温度如何抹平边界','横轴 ε−μ，纵轴 f；化学势固定为零，观察 −0.2 至 0.2 eV。',[('T','温度 T / K',0,1000,5,300)],'独立费米态的平衡占据；这里固定 μ，不是在固定密度条件下求真实材料 μ(T)。T=0 使用阶跃，边界显示 1/2 的约定。<a href="chapters/03-statistics.html">读相关章节</a>'),
        lab_widget('landau','Landau 自由能：双阱怎样形成','f(m)=am²/2+m⁴/4−hm，b=1；横纵轴都是无量纲模型变量。',[('a','二次系数 a',-2,2,0.05,-1),('h','外场 h',-0.5,0.5,0.05,0)],'显示 m∈[−2,2] 的多项式；标记只表示绘图区内全局最低点的数值估计，零场可能有两个等价最低点。<a href="chapters/16-phase-transitions.html">读相关章节</a>'),
        lab_widget('ssh','SSH：能谱以外，看看绕行','左图为两带色散，右图为 (dx,dy)=(t₁+t₂ cos k,t₂ sin k) 的闭合轨迹。',[('t1','胞内跃迁 t₁',0.1,2,0.05,0.5),('t2','胞间跃迁 t₂',0.1,2,0.05,1)],'正的实跃迁、晶格周期为 1、交错在位能为零；绕数取固定晶胞与方向约定。本交互图只计算体谱；<a href="chapters/28-ssh-boundaries.html#simulation-ssh_open">开链谱与端态数值图见第 28 章</a>。','<svg class="ssh-loop" viewBox="0 0 360 300" role="img" aria-label="SSH d 平面绕行轨迹"></svg>'),
        lab_widget('diffraction','有限链衍射：原子数与峰宽','计算 I(q)=|Σⱼ exp(iqja)|²/N²，横轴 qa，纵轴为归一化强度。',[('N','散射中心数 N',2,40,1,10)],'一维等距、相同点散射中心、弹性单次散射；a=1，不含复杂原子形状因子。<a href="chapters/05-reciprocal.html">读相关章节</a>')]
    return '<div class="page-wrap labs-page"><p class="eyebrow">EXPERIMENTS AND CHAPTER EXPLAINERS</p><h1>把物理，调给自己看。</h1><p class="lead">先预测参数改变会发生什么，再拖动滑块验证。曲线是模型的结果，旁边的假设也是结果的一部分。</p><nav class="anchor-nav" aria-label="交互实验目录"><a href="#chapter-explorers">36 组章节图解</a>'+''.join(f'<a href="#{x}">{name}</a>' for x,name in [('band','紧束缚'),('phonon','声子'),('fermi','费米分布'),('landau','相变'),('ssh','SSH'),('diffraction','衍射')])+'</nav>'+''.join(widgets)+chapter_explorers()+'</div>'

def write(path,text):
    target=ROOT/path
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('w',encoding='utf-8',newline='\n') as handle:
        handle.write(text)

def build():
    assert len(CHAPTERS)==36
    write_schematics(ROOT)
    visuals=visual_inventory()
    pages=[('index.html','课程首页',home()),('roadmap.html','学习路线',roadmap()),('reference.html','概念与公式速查',reference()),('resources.html','延伸阅读',resources()),('labs.html','交互实验',labs()),('models.html','经典模型与数值仿真',models_page()),('explore.html','参数探索与逐模型任务',explore_page()),('derivations.html','公式与结论的推导索引',index_page())]
    for name,title,body in pages:
        if name=='models.html':
            body=body.replace('<section id="reproducibility">',textbook_gallery()+visual_gallery()+'<section id="reproducibility">')
            body=body.replace('<a href="#numerical-gallery">浏览仿真图像</a>','<a href="#textbook-gallery">参考教材原图</a><a href="#numerical-gallery">默认模型图</a><a href="#study-gallery">参数依赖图</a><a href="#schematic-gallery">全章示意图</a>')
        if name=='resources.html':
            body=body.replace('正文、算例、习题与手工绘制的示意图为本项目内容；没有搬运参考讲义全文或原图。',f'正文、算例、习题与自绘示意图为本项目内容。另从 OpenStax 开放教材两卷中选取 {visuals["textbook_figure_count"]} 幅原图，覆盖数学、量子、统计、晶体、振动与电子等主题；图旁保留书名、章节、图号、许可与裁切说明。可从<a href="models.html#textbook-gallery">教材原图目录</a>逐图查阅。所用图片及其裁切版本按 CC BY-NC-SA 4.0 非商用、署名、相同方式共享；详细记录见<a href="assets/references/README.md">原图与许可说明</a>。')
        if name=='index.html':
            body=body.replace('<section id="curriculum">',f'<section class="visual-overview"><h2>在图中辨认结构，在数据中检查预测</h2><p>先用<a href="models.html#textbook-gallery">{visuals["textbook_figure_count"]} 幅参考教材原图</a>建立基础直觉，再结合<a href="models.html#schematic-gallery">{visuals["schematic_count"]} 幅本教程符号与结构示意</a>；基础章节的自绘图可按需展开。<a href="models.html#study-gallery">{visuals["study_count"]} 项参数研究、{visuals["study_figure_groups"]} 组新增仿真图</a>配合参数与原始数据，展示模型怎样回应变化。</p></section><section id="curriculum">')
        write(name,layout(title,'面向初学者的中文凝聚态物理理论教程：由浅入深，配合推导、例题和交互实验。',body,current=name[:-5]))
    for i,c in enumerate(CHAPTERS):
        toc=''.join(f'<a href="#section-{j}">{t}</a>' for j,(t,_) in enumerate(c['sections']))
        numerical_toc=''.join(f'<a href="#simulation-{key}">数值：{SIM_CASES[key]["title"].split("：")[0]}</a><a href="#task-{key}">参数探究</a>' for key in c.get('simulations',[]))
        prev=CHAPTERS[i-1] if i>0 else None
        nxt=CHAPTERS[i+1] if i<len(CHAPTERS)-1 else None
        navigation='<nav class="chapter-pagination" aria-label="章节切换">'+(f'<a href="{prev["slug"]}.html"><small>上一章</small>{prev["title"]}</a>' if prev else '<a href="../index.html"><small>返回</small>课程首页</a>')+(f'<a href="{nxt["slug"]}.html"><small>下一章</small>{nxt["title"]}</a>' if nxt else '<a href="../resources.html"><small>接下来</small>延伸阅读</a>')+'</nav>'
        body=f'<div class="reading-layout"><article class="lesson">{chapter_body(c,i)}<div class="lesson-completion"><button class="button mark-complete" data-slug="{c["slug"]}" aria-pressed="false">标记已学</button><span class="muted">进度保存在本机浏览器</span></div>{navigation}</article><aside class="page-toc" aria-label="本章目录"><p>本章内容</p>{toc}<a href="#derivations">正文推导的展开与收起</a><a href="#example">算例</a>{numerical_toc}<a href="#exercises">章末练习</a><a href="#selftest">自测与交互图解</a><button class="text-button print-page" type="button">打印 / 保存 PDF</button></aside></div>'
        write(Path('chapters')/(c['slug']+'.html'),layout(c['title'],c['intro'],body,'../',c['slug']))
    book=f'<div class="page-wrap narrow book"><header><p class="eyebrow">THE COMPLETE PRIMER</p><h1>凝聚态物理理论入门</h1><p class="lead">{TOTAL} 章与参数探索附录连续阅读版，含 {sum(map(len,DERIVATIONS.values()))} 个推导单元、{WORKED_ANSWERS} 道详细解答（含 {QUIZZES} 道选择题）、36 组自测图解与 14 项逐模型探究。打印时自动展开习题提示、详细解答、图解与任务命令，建议选择 A4 并关闭浏览器页眉页脚。</p><button class="button print-page" type="button">打印 / 保存整本 PDF</button></header>'+''.join('<article class="book-chapter">'+chapter_body(c,i,True)+'</article>' for i,c in enumerate(CHAPTERS))+'<article class="book-chapter">'+exploration_content(book=True)+'</article></div>'
    book=book.replace('36 组自测图解与 14 项逐模型探究。',f'36 组自测图解、{visuals["textbook_figure_count"]} 幅教材原图、{visuals["schematic_count"]} 幅正文示意图、{visuals["study_figure_groups"]} 组新增参数依赖图与 14 项逐模型探究。')
    write('book.html',layout('整本连续阅读',f'凝聚态物理入门全部 {TOTAL} 章，适合打印与连续阅读。',book,current='book'))
    index=[dict(title=c['title'],number=f'{i:02}',url=f'chapters/{c["slug"]}.html',excerpt=c['intro'],text=plain(chapter_body(c,i))+' '+' '.join(en for term,en,text,s in GLOSSARY if s==c['slug'])) for i,c in enumerate(CHAPTERS)]
    index.extend(dict(title=t,number='',url=n,excerpt=d,text=d) for n,t,d in [('reference.html','概念与公式速查','术语 中英文 符号 常数 公式'),('models.html','经典模型与数值仿真','Ising XXZ Kitaev Hubbard graphene Haldane QWZ SSH Monte Carlo 图像 数据'),('labs.html','六个交互实验','tight binding phonon fermi landau SSH diffraction 声子 衍射'),('roadmap.html','12 周学习路线','学习计划 先修 入门'),('resources.html','延伸阅读','参考文献 开放讲义 MIT Tong')])
    index.append(dict(title='参数探索与逐模型任务',number='',url='explore.html',excerpt='配置、参数扫描、数据解读与 SSH 完整算例。',text=plain(exploration_content())))
    index.append(dict(title='公式与结论的推导索引',number='',url='derivations.html',excerpt='前提、中间式、近似、定理条件与适用范围。',text=plain(index_page())))
    write('assets/search-index.js','window.COURSE_SEARCH = '+json.dumps(index,ensure_ascii=False).replace('</','<\\/')+';\n')
    write('docs/formula-origins.json',json.dumps(origin_inventory(),ensure_ascii=False,indent=2)+'\n')
    write('docs/visual-index.json',json.dumps(visuals,ensure_ascii=False,indent=2)+'\n')
    print(f'Illustrated lessons: {visuals["textbook_figure_count"]} textbook figures, {visuals["schematic_count"]} schematics ({len(visuals["supplementary_schematics"])} optional), {visuals["study_count"]} parameter studies / {visuals["study_figure_groups"]} numerical figure groups.')
    print(f'Generated {len(CHAPTERS)} chapters, 9 companion pages, {len(GLOSSARY)} glossary terms, {EXERCISES} exercises, {len(INVESTIGATIONS)} parameter investigations, {QUIZZES} detailed quizzes, {EXERCISES} worked exercise answers and {sum(map(len,DERIVATIONS.values()))} derivation units.')

if __name__=='__main__':
    build()
