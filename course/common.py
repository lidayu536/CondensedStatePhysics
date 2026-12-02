PARTS = [
    ("建立语言", "从日常材料问题出发，补齐够用的数学、量子与统计基础。"),
    ("看见晶体", "在实空间与倒空间之间切换，把原子振动变成声子。"),
    ("理解电子", "从电子气走到能带，解释材料为什么导电。"),
    ("走向多体", "用相互作用、对称性和集体行为理解新的物态。"),
    ("连接现代主题", "学习响应、无序、拓扑、低维物理和计算方法。"),
    ("把理论用起来", "连接可观测量，用完整的小项目检验自己的理解。"),
]

REFERENCES = {
    "solid": ("David Tong · Solid State Physics", "https://davidtong.org/teaching/solid-state-physics/", "能带、电子动力学、声子；适合在核心章节之后补完整推导。"),
    "stat": ("David Tong · Statistical Physics", "https://davidtong.org/teaching/statistical-physics/", "系综、量子气体与相变；本科统计物理补充。"),
    "mitstat": ("MIT OCW 8.333 · Statistical Mechanics I", "https://ocw.mit.edu/courses/8-333-statistical-mechanics-i-statistical-mechanics-of-particles-fall-2013/", "Mehran Kardar 的研究生课程，含讲义、视频与习题，作为进阶材料。"),
    "mitsolid": ("MIT OCW 8.511 · Theory of Solids I", "https://ocw.mit.edu/courses/8-511-theory-of-solids-i-fall-2004/", "Patrick Lee 的研究生课程；电子、声子、超导与量子霍尔的后续学习。"),
    "field": ("David Tong · Statistical Field Theory", "https://davidtong.org/teaching/statistical-field-theory/", "相变、关联、重整化群和连续对称性；需先完成统计基础。"),
    "hall": ("David Tong · Quantum Hall Effect", "https://davidtong.org/teaching/quantum-hall-effect/", "从朗道能级到整数量子霍尔，再进入分数量子霍尔与拓扑序。"),
    "topo": ("TU Delft / QuTech · Topology in Condensed Matter", "https://topocondmat.org/", "带模型、对称性、体边对应和拓扑分类；开放的交互课程。"),
    "ssh": ("Asbóth、Oroszlány、Pályi · A Short Course on Topological Insulators", "https://arxiv.org/abs/1509.02295", "从 SSH 链出发的作者开放讲义；用于深入绕数与边界态。"),
}

CHAPTERS = []

def add(slug, part, title, intro, prereq, goals, sections, example, pitfalls, exercises, takeaway, refs, lab=None, quiz=None):
    CHAPTERS.append(dict(slug=slug, part=part, title=title, intro=intro, prereq=prereq,
                         goals=goals, sections=sections, example=example, pitfalls=pitfalls,
                         exercises=exercises, takeaway=takeaway, refs=refs, lab=lab, quiz=quiz))
