from math import pi
from . import add
from .primitives import *

def basis(c):
    a=(145,0);b=(55,-90)
    for j in range(3):
        for i in range(4):
            x=75+i*a[0]+j*b[0];y=285+j*b[1]
            if i<3:c.line(x,y,x+a[0],y,LINE,2)
            if j<2:c.line(x,y,x+b[0],y+b[1],LINE,2)
            c.circle(x,y,8,BLUE);c.circle(x+42,y-20,8,RED)
    c.path('M220 285 L365 285 L420 195 L275 195 Z',GREEN,3,fill='#14776a10')
    c.arrow(220,285,365,285,GREEN,3);c.arrow(220,285,275,195,GREEN,3)
    c.text(300,310,'a₁',GREEN);c.text(233,224,'a₂',GREEN)
    c.heading(360,35,'蓝点 + 红点构成同一基元')
    c.note('平移复制的是整个基元；颜色表示不同胞内位置')
add('04-crystals',1,'lattice-and-basis','布拉菲平移复制整个基元',
    '平行四边形框出一个原胞。每个蓝色布拉菲格点附着一组蓝、红胞内位置，按同样的两个基矢平移复制，形成带基元的结构；图是二维几何示意。',
    '只平移红点、保留蓝点不动，还是同一种晶体的平移对称操作吗？','counting',basis)

def reciprocal(c):
    cx=365;cy=192;s=100
    c.rect(cx-s/2,cy-s/2,s,s,'#14776a15',GREEN)
    for i in range(-2,3):
        for j in range(-1,2):c.circle(cx+s*i,cy+s*j,6,BLUE)
    c.arrow(cx,cy,cx+s,cy,RED);c.arrow(cx,cy,cx,cy-s,RED)
    c.text(cx+62,cy+24,'b₁',RED);c.text(cx-25,cy-65,'b₂',RED)
    c.text(cx,cy+2,'Γ',size=20,anchor='end')
    c.line(cx+s/2,60,cx+s/2,320,GREEN,2,'6 5')
    c.text(560,68,'到 Γ 与 G 等距',GREEN,21)
    c.text(cx+s,cy+30,'G',BLUE,21)
    c.text(cx-125,65,'倒格点',BLUE,21)
    c.note('第一布里渊区由最近倒格点的垂直平分面围成')
add('05-reciprocal',3,'reciprocal-wigner-seitz','第一布里渊区是倒空间的 Wigner–Seitz 胞',
    '蓝点是二维方形倒格子。绿色方框是原点 Γ 的最近邻垂直平分线围成的区域；右侧虚线是 Γ 与相邻 G 的等距线。这里只示意方格，其他晶格的区形状不同。',
    '为什么绿色边界上的 k 与 k−G 两个自由电子态恰好等能？','bragg',reciprocal)

def vibration(c):
    c.heading(360,35,'二原子晶胞：长波极限的两种相对运动')
    for y,title,optical in ((130,'声学：同向',False),(255,'光学：反向',True)):
        c.text(25,y,title,size=20,anchor='start')
        xs=[245,330,430,515,615]
        for j in range(len(xs)-1):c.line(xs[j],y,xs[j+1],y,LINE,4)
        for j,x in enumerate(xs):
            big=j%2==1;c.circle(x,y,17 if big else 11,RED if big else BLUE)
            dx=(-18 if big else 36) if optical else 30
            c.arrow(x,y-35,x+dx,y-35,GREEN,3)
        c.bracket(245,430,y+37,'一个晶胞')
    c.text(590,65,'小球 M，大球 2M',MUTED,20)
    c.note('光学长波模式反向振动，位移大小还须满足质心条件',365)
add('06-vibrations',2,'diatomic-relative-motion','声学支与光学支首先区别在相对运动',
    '同一行的箭头表示某一时刻的位移方向。示意取两种质量 M、2M：声学 q→0 模中同向平移，光学 q→0 模中反向且重原子的位移较小，使胞内质心不动。箭头不是传播速度。',
    '若只看所有原子的平均位移，为什么可能漏掉光学模式？','diatomic',vibration)

def normal_modes(c):
    c.heading(210,42,'一个模式包含许多原子的协同运动')
    xs=[80,140,200,260,320,380];ys=[210,185,185,210,235,235]
    for j in range(5):c.line(xs[j],ys[j],xs[j+1],ys[j+1],LINE,4)
    for x,y in zip(xs,ys):c.circle(x,y,11,BLUE)
    c.line(55,210,410,210,MUTED,2,'5 5')
    c.arrow(440,205,495,205,GREEN)
    for j in range(5):
        y=285-j*47;c.line(525,y,640,y,INK,3);c.text(705,y,f'n={j}',size=20,anchor='end')
    c.arrow(510,285,510,238,RED);c.text(480,259,'ℏω',RED,20)
    c.note('把正常模量子化；一只声子不是某一个原子')
add('07-phonons',0,'collective-mode-ladder','声子的量子数属于正常模',
    '左侧是一种集体振动的位移图，右侧是该模式的等间隔能级。增加一个声子是增加该模式的激发数，并非给某一个原子贴上“声子”标签。能级间距为同一模式的 ℏω。',
    '若换成另一波矢模式，左侧位移图和右侧能级间距分别会怎样变化？','quantize',normal_modes)
