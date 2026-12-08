"""Two-dimensional bonds, local update rules, winding and strip geometry."""
from math import pi,sqrt
from . import add
from .primitives import *

def square_bonds(c):
    c.heading(360,35,'方格的最近邻与次近邻是不同几何关系')
    xs=[235,360,485];ys=[90,200,310]
    for y in ys:
        for x in xs[:-1]:c.line(x,y,x+125,y,BLUE,4)
    for x in xs:
        for y in ys[:-1]:c.line(x,y,x,y+110,BLUE,4)
    for x in (235,485):
        for y in (90,310):c.line(360,200,x,y,RED,3,'7 6')
    for y in ys:
        for x in xs:c.circle(x,y,12,BLUE)
    c.circle(360,200,22,'none',GREEN,3)
    c.text(600,144,'轴向最近邻',BLUE);c.text(600,181,'跃迁 t',BLUE,size=24)
    c.text(115,216,'对角次近邻',RED);c.text(115,252,'跃迁 t′',RED,size=24)
    c.note('轴向位移生成 cos kₓ、cos kᵧ；对角位移生成两者的乘积',365)
add('31-square-lattice',0,'square-neighbor-bonds','实空间的每类键对应不同的动量依赖',
    '中心格点的蓝色轴向键通向四个最近邻，红色虚线通向四个对角次近邻。每类位移与其反向成对后得到余弦项；图只规定键的几何，不为 t、t′ 的符号或大小赋值。',
    '为什么四条对角键的相位和可以整理成 cos kₓ cos kᵧ，而不是单个 cos kₓ？','band',square_bonds)

def honeycomb_bonds(c):
    # Physical Cartesian δ vectors, with screen y inverted.
    a=(350,175);bs=[(350,280),(350+sqrt(3)*52.5,122.5),(350-sqrt(3)*52.5,122.5)]
    c.heading(360,32,'三个 A→B 近邻位移与两条 Bravais 平移')
    for x,y in bs:c.line(a[0],a[1],x,y,MUTED,5)
    c.arrow(350,280,bs[1][0],bs[1][1],GREEN,4)
    c.arrow(350,280,bs[2][0],bs[2][1],RED,4)
    c.site(*a,'A',BLUE,14)
    for x,y in bs:c.circle(x,y,14,RED)
    c.text(350,315,'B：δ₁ = (0, −a)',RED)
    c.text(505,102,'B：δ₂',RED);c.text(202,102,'B：δ₃',RED)
    c.text(405,223,'a₁',GREEN,size=25);c.text(294,223,'a₂',RED,size=25)
    c.text(110,190,'a 为近邻距离',size=20)
    c.text(575,205,'|a₁| = |a₂|',size=21);c.text(575,241,'= √3 a',GREEN,size=24)
    c.note('a₁ = δ₂ − δ₁，a₂ = δ₃ − δ₁；箭头方向按物理坐标定义',365)
add('32-honeycomb-graphene',0,'honeycomb-basis-and-vectors','蜂窝的近邻键不是 Bravais 晶格基矢',
    '蓝点 A 与三个红点 B 构成一个近邻三叉。屏幕向上是物理正 y，因此 δ₁ 指向下方。连接两个 B 点的绿色、红色有向线分别为 a₁ = δ₂−δ₁、a₂ = δ₃−δ₁，长度为近邻距离的 √3 倍。图遵守本章位移约定，只展示局部几何。',
    '为什么 δ₁ 本身不能把整个蜂窝晶格平移到同一套 A 子晶格上？','bonds',honeycomb_bonds)

def metropolis_flip(c):
    for cx,sign,title in ((180,1,'翻转前'),(540,-1,'翻转后')):
        c.heading(cx,35,title)
        for dx,dy in ((0,-85),(85,0),(0,85),(-85,0)):
            c.line(cx,190,cx+dx,190,LINE,4)
            c.spin(cx+dx,190+dy,pi/2,BLUE,39)
        c.circle(cx,190,31,PALE,GREEN,3)
        c.spin(cx,190,sign*pi/2,BLUE if sign>0 else RED,46)
    c.arrow(310,190,410,190,GREEN,4);c.text(360,145,'试翻转',GREEN)
    c.text(360,298,'h = 0，四邻居均向上：ΔE = 8J',RED,size=23)
    c.note('是否接受要比较随机数与 min(1, e^(−βΔE))，不只看 ΔE 的正负',365)
add('33-ising-monte-carlo',1,'metropolis-four-neighbor-flip','单点试翻转只需计算四条受影响的键',
    '图中只翻转中心自旋，四个邻居保持向上。在本章 −J sᵢsⱼ、h = 0 的约定下，四条键各增加 2J，因此总变化为 8J。图是一项指定局部组态的能量记账，不是 Monte Carlo 抽样得到的典型构型。',
    '同样的中心上自旋，如果四邻居中有两个向上、两个向下，ΔE 会变成多少？','metropolis',metropolis_flip)

def plaquette_winding(c):
    # Counterclockwise in Cartesian coordinates: bottom-right → top-right → top-left → bottom-left.
    pts=[(480,275),(480,105),(240,105),(240,275)]
    vals=[('0',0),('π/2',pi/2),('π',pi),('3π/2',3*pi/2)]
    for i,(x,y) in enumerate(pts):
        xx,yy=pts[(i+1)%4];c.line(x,y,xx,yy,LINE,3)
    for (x,y),(label,angle) in zip(pts,vals):
        c.circle(x,y,30,PALE,'none');c.spin(x,y,angle,BLUE,43)
        c.text(x+(60 if x>360 else -60),y,label,size=23)
    c.arrow(500,235,500,150,GREEN,4)
    c.arrow(435,84,290,84,GREEN,4)
    c.arrow(220,145,220,230,GREEN,4)
    c.arrow(285,296,430,296,GREEN,4)
    c.text(360,165,'逆时针一圈',GREEN);c.text(360,208,'q = +1',GREEN,size=28)
    c.note('每条边先把相位差卷回 (−π, π]，本例四项均为 π/2',365)
add('34-xy-bkt',1,'wrapped-plaquette-winding','离散涡旋计数必须先处理相位分支',
    '蓝色箭头是四个格点的平面自旋。沿绿色逆时针回路逐边求相位差，并将每项卷回 (−π, π]，四项都为 π/2，总和 2π，故绕数为 +1。图展示一个有涡旋的局部构型，不表示热平衡出现概率或涡核精确形状。',
    '最后一条边从 3π/2 到 0，直接相减与先 wrap 的结果为何不同？','gradient',plaquette_winding)

def chern_strip(c):
    c.heading(360,32,'x 周期、y 开放：上下边界连接体与真空')
    c.rect(85,105,550,180,PALE,LINE,8)
    for x in range(110,630,52):
        for y in (140,190,240):c.circle(x,y,4,LINE)
    c.line(85,105,635,105,GREEN,6);c.line(85,285,635,285,RED,6)
    c.arrow(185,105,335,105,GREEN,5);c.arrow(535,285,385,285,RED,5)
    c.text(360,77,'真空：C = 0',MUTED)
    c.text(360,318,'真空：C = 0',MUTED)
    c.text(360,195,'有能隙的二维体：C ≠ 0',size=24)
    c.text(60,195,'y');c.arrow(60,160,60,110,MUTED,2)
    c.text(673,270,'x');c.arrow(650,240,700,240,MUTED,2)
    c.note('箭头只示意两边沿同一 x 轴反向传播；具体方向由模型约定决定',365)
add('35-chern-models',2,'chern-strip-bulk-edge','条带几何把体能隙与边缘传播分开',
    '矩形内部是有隙的 Chern 绝缘体，上下边界外都是真空。若每侧只有一条净手性边缘分支，两边沿共同 x 轴的传播方向相反。箭头方向只作示例，不能据此指定 C 的符号；能谱、群速度与符号须由本章 Hamiltonian 计算。',
    '如果改成 y 方向也周期的环面，图中这两条物理边缘还存在吗？','edge',chern_strip)
