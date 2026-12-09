PARTS = [
    ("建立语言", "从日常材料问题出发，补齐够用的数学、量子与统计基础。"),
    ("看见晶体", "在实空间与倒空间之间切换，把原子振动变成声子。"),
    ("理解电子", "从电子气走到能带，解释材料为什么导电。"),
    ("走向多体", "用相互作用、对称性和集体行为理解新的物态。"),
    ("连接现代主题", "学习响应、无序、拓扑、低维物理和计算方法。"),
    ("把理论用起来", "连接可观测量，用完整的小项目检验自己的理解。"),
    ("一维经典模型", "从精确可解模型到有限链数值，把关联、量子临界和边界态逐个算清。"),
    ("二维经典模型", "从方格与蜂窝能带，进入 Monte Carlo、涡旋与 Chern 绝缘体。"),
]

REFERENCES = {
    "openstax": ("OpenStax · University Physics Volume 3", "https://openstax.org/books/university-physics-volume-3/pages/9-introduction", "量子与凝聚态入门；本教程选用波包、波函数、晶体、衍射与电子等原图，图旁注明出处与 CC BY-NC-SA 4.0 非商用许可。"),
    "openstax-waves": ("OpenStax · University Physics Volume 1", "https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance", "用固定端弦的教材正常模图建立振动直觉；图注明确区分它与离散周期原子链的边界条件。"),
    "solid": ("David Tong · Solid State Physics", "https://davidtong.org/teaching/solid-state-physics/", "能带、电子动力学、声子；适合在核心章节之后补完整推导。"),
    "stat": ("David Tong · Statistical Physics", "https://davidtong.org/teaching/statistical-physics/", "系综、量子气体与相变；本科统计物理补充。"),
    "mitstat": ("MIT OCW 8.333 · Statistical Mechanics I", "https://ocw.mit.edu/courses/8-333-statistical-mechanics-i-statistical-mechanics-of-particles-fall-2013/", "Mehran Kardar 的研究生课程，含讲义、视频与习题，作为进阶材料。"),
    "mitsolid": ("MIT OCW 8.511 · Theory of Solids I", "https://ocw.mit.edu/courses/8-511-theory-of-solids-i-fall-2004/", "Patrick Lee 的研究生课程；电子、声子、超导与量子霍尔的后续学习。"),
    "field": ("David Tong · Statistical Field Theory", "https://davidtong.org/teaching/statistical-field-theory/", "相变、关联、重整化群和连续对称性；需先完成统计基础。"),
    "hall": ("David Tong · Quantum Hall Effect", "https://davidtong.org/teaching/quantum-hall-effect/", "从朗道能级到整数量子霍尔，再进入分数量子霍尔与拓扑序。"),
    "topo": ("TU Delft / QuTech · Topology in Condensed Matter", "https://topocondmat.org/", "带模型、对称性、体边对应和拓扑分类；开放的交互课程。"),
    "ssh": ("Asbóth、Oroszlány、Pályi · A Short Course on Topological Insulators", "https://arxiv.org/abs/1509.02295", "从 SSH 链出发的作者开放讲义；用于深入绕数与边界态。"),
    "tfim": ("Mbeng、Russomanno、Santoro · The quantum Ising chain for beginners", "https://arxiv.org/abs/2009.09208", "量子 Ising 链的作者讲义，含 Jordan—Wigner、边界宇称、关联与数值方法。"),
    "spinchain": ("Jules Lamers · A pedagogical introduction to quantum integrability", "https://arxiv.org/abs/1501.06805", "以 XXZ 链介绍坐标 Bethe ansatz 和可积性，适合继续学习精确解。"),
    "kitaev": ("Alexei Kitaev · Unpaired Majorana fermions in quantum wires", "https://arxiv.org/abs/cond-mat/0010440", "一维拓扑超导与未配对 Majorana 边界自由度的原始论文。"),
    "graphene": ("Castro Neto 等 · The electronic properties of graphene", "https://arxiv.org/abs/0709.1163", "蜂窝紧束缚、Dirac 电子及石墨烯电子性质的作者综述。"),
    "fhs": ("Fukui、Hatsugai、Suzuki · Chern Numbers in Discretized Brillouin Zone", "https://arxiv.org/abs/cond-mat/0503172", "离散布里渊区上规范不变链变量算法的原始论文；使用时须统一 Berry 符号约定。"),
    "qwz": ("Qi、Wu、Zhang · Topological quantization of the spin Hall effect", "https://arxiv.org/abs/cond-mat/0505308", "两带晶格模型与拓扑输运的原始论文；本教程选用常见等价参数化。"),
    "haldane": ("TU Delft / QuTech · Haldane model, Berry curvature, and Chern number", "https://topocondmat.org/w4-haldane/haldane-model/", "从蜂窝晶格、谷质量到 Chern 相与边缘的教学推导。"),
    "liebu": ("Lieb、Wu · Exact solution of the one-dimensional Hubbard model", "https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.20.1445", "一维排斥 Hubbard 模型的精确解；与有限链电荷间隔相区分。"),
    "dft": ("Walter Kohn · Nobel Lecture: Electronic structure of matter", "https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.71.1253", "密度泛函的变分基础和 Kohn—Sham 构造；区分精确理论与泛函近似。"),
    "onsager": ("Lars Onsager · Crystal Statistics I", "https://journals.aps.org/pr/abstract/10.1103/PhysRev.65.117", "零场二维 Ising 自由能与临界条件的原始论文。"),
    "yang": ("C. N. Yang · The Spontaneous Magnetization of a Two-Dimensional Ising Model", "https://journals.aps.org/pr/abstract/10.1103/PhysRev.85.808", "二维 Ising 自发磁化的原始精确计算；需满足零场、无限体系等条件。"),
    "toeplitz": ("Deift、Its、Krasovsky · Toeplitz matrices and determinants", "https://arxiv.org/abs/1207.4990", "数学作者关于 Toeplitz 行列式、强 Szegő 定理及 Ising 关联的论文。"),
}

CHAPTERS = []

def add(slug, part, title, intro, prereq, goals, sections, example, pitfalls, exercises, takeaway, refs, lab=None, quiz=None):
    CHAPTERS.append(dict(slug=slug, part=part, title=title, intro=intro, prereq=prereq,
                         goals=goals, sections=sections, example=example, pitfalls=pitfalls,
                         exercises=exercises, takeaway=takeaway, refs=refs, lab=lab, quiz=quiz))
