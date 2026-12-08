from math import pi
from . import add
from .primitives import *

def local_fock(c):
    labels=[('空态','|0⟩',()),('上自旋','|↑⟩',(pi/2,)),('下自旋','|↓⟩',(-pi/2,)),('双占据','|↑↓⟩',(pi/2,-pi/2))]
    for j,(name,ket,spins) in enumerate(labels):
        x=95+j*175;c.rect(x-65,105,130,160,PALE,LINE,12);c.text(x,70,name,size=22)
        c.ellipse(x,185,43,36,'none',MUTED)
        for i,a in enumerate(spins):c.spin(x+(i-(len(spins)-1)/2)*28,185,a,BLUE if a>0 else RED,44)
        c.text(x,300,ket,size=24)
    c.note('一个空间轨道包含两个自旋模，因此局域 Fock 空间有四态',365)
add('13-second-quantization',0,'local-four-state-basis','用占据数标记一格点的四个局域态',
    '一个空间轨道有上、下自旋两个独立费米模，每模占据为 0 或 1。四个框列出全部局域基态。双占据是允许的 Hilbert 空间状态；它在 Hubbard 模型中是否昂贵，还取决于 U。',
    '若有 L 个格点且不固定粒子数，为什么总维数为 4ᴸ？','fock',local_fock)

def superexchange(c):
    for x,y in ((100,255),(230,255),(490,255),(620,255)):
        c.circle(x,y,23,'none',MUTED)
    c.spin(100,255,pi/2,BLUE);c.spin(230,255,-pi/2,RED)
    c.spin(490,255,-pi/2,RED);c.spin(620,255,pi/2,BLUE)
    c.circle(315,100,23,'none',MUTED);c.circle(410,100,23,'none',MUTED)
    c.spin(304,100,pi/2,BLUE,34);c.spin(326,100,-pi/2,RED,34)
    c.arrow(230,215,315,145,GREEN,4);c.arrow(410,145,490,215,GREEN,4)
    c.text(240,150,'t',GREEN,23);c.text(475,150,'t',GREEN,23)
    c.text(360,40,'中间：一空一双',size=22);c.text(360,175,'代价 U',RED,22)
    c.text(165,310,'起始：各自单占据',size=21);c.text(555,310,'两次跃迁后的交换',size=21)
    c.note('虚过程访问高能空间；低能交换尺度为 t²/U',365)
add('14-interactions',3,'virtual-doublon-exchange','两次虚跃迁怎样交换低能自旋',
    '下方两端是各格点单占据的低能构型，上方是一次跃迁可到达的一空一双中间构型。中间态付出能量 U，两次跃迁使低能自旋发生交换。图只列一种过程，实际系数与 singlet/triplet 的符号须按反对易关系相加。',
    '为什么不能只按这条图上画出的一种路径就断言交换系数恰好等于 t²/U？','exchange',superexchange)

def domain_wall(c):
    c.heading(360,38,'经典 Ising 的一条反向键就是一个畴壁')
    xs=[80+80*j for j in range(8)]
    for j in range(7):c.line(xs[j],190,xs[j+1],190,RED if j==3 else LINE,6)
    for j,x in enumerate(xs):c.spin(x,190,pi/2 if j<4 else -pi/2,BLUE if j<4 else GREEN,65)
    c.text(200,100,'上向畴',BLUE,23);c.text(520,100,'下向畴',GREEN,23)
    c.arrow(360,113,360,160,RED,3);c.text(360,88,'畴壁',RED,22)
    c.text(200,275,'同向键能 −J',size=22);c.text(520,275,'反向键能 +J',size=22)
    c.note('此处 H=−JΣsisj、J>0；单条畴壁相对同向键多付 2J',350)
add('15-magnetism',1,'ising-domain-wall','磁矩存在与整条链同向是两件事',
    '箭头代表经典变量 s=±1，左右都有局域磁矩，却由一条反向键分成两个畴。固定 H=−JΣsᵢsⱼ、J>0 时，反向键比同向键多付 2J。本图是经典构型，不能把它当量子反铁磁基态。',
    '若有限温度能产生许多畴壁，局部仍有磁矩为何不保证无限远关联非零？','moments',domain_wall)

def correlation_domains(c):
    patterns=[[1,1,1,-1,-1,1,-1,1],[1,1,1,1,1,-1,-1,-1]]
    for row,(p,title) in enumerate(zip(patterns,['短关联：较快失去方向记忆','长关联：较大区域协同'])):
        y=125+130*row;c.heading(360,y-60,title)
        for j,s in enumerate(p):c.spin(85+j*78,y,pi/2 if s>0 else -pi/2,BLUE if s>0 else RED,45)
    c.bracket(85,241,165,'较短尺度')
    c.bracket(85,397,295,'较长尺度 ξ')
    c.note('构型帮助理解“空间记忆”，ξ 本身须由相关函数定义',365)
add('16-phase-transitions',2,'spatial-correlation-domains','关联长度描述方向记忆保留多远',
    '两排箭头只示意不同大小的相关区域，不是抽样得到的平衡自旋构型，也不能从一张图直接精确读出 ξ。真正关联长度来自相关函数的大距离行为或动量响应的宽度。',
    '若 χ(q) 的峰变窄，实空间的相关区域应变大还是变小？','correlation',correlation_domains)

def meissner(c):
    c.rect(250,65,420,245,'#14776a12',GREEN,8);c.text(460,88,'超导体',GREEN,23)
    c.line(250,45,250,320,GREEN,3);c.text(250,340,'x=0',GREEN,20)
    for x,l in ((90,110),(160,110),(230,110),(290,70),(345,40),(400,20),(470,5)):
        if l>8:c.arrow(x,195+l/2,x,195-l/2,BLUE,3)
        else:c.circle(x,195,3,BLUE)
    c.text(130,270,'外部磁场',BLUE,21);c.text(535,190,'深处 B≈0',GREEN,23)
    c.bracket(260,365,280,'穿透尺度 λ')
    c.note('London 半无限体示意；表面电流屏蔽磁场，非“零电阻”一项即足够',365)
add('17-superconductivity',0,'meissner-penetration','磁场在表面附近衰减，深处被排斥',
    '竖箭头表示平行于表面的磁场强度，箭头变短强调在 London 模型中的穿透衰减。箭头长度为示意，并非材料拟合；本图只讨论无涡旋半无限超导体，不能替代有限几何或混合态分析。',
    '理想导体的磁通冻结为什么不能直接替代这一平衡 Meissner 图像？','london',meissner)
