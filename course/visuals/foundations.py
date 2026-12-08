from math import pi,cos,sin
from . import add
from .primitives import *

def scales(c):
    c.arrow(95,300,95,55);c.text(65,42,'能量',size=21)
    for y in (85,115,145):c.line(145,y,340,y,MUTED,3)
    for y in (235,270,295):c.line(145,y,340,y,BLUE,4)
    c.rect(125,210,235,105,PALE,LINE,10)
    for y in (235,270,295):c.line(145,y,340,y,BLUE,4)
    c.text(430,115,'高能自由度',MUTED,22,anchor='start')
    c.arrow(370,158,370,218,RED);c.text(405,190,'Δhigh',RED,22,anchor='start')
    c.text(430,255,'保留低能状态',BLUE,22,anchor='start')
    c.arrow(640,288,640,215,GREEN);c.text(580,310,'探测 / 热激发',GREEN,20)
    c.note('能量窗分离后，再检查被消去自由度的虚跃迁修正')
add('00-orientation',1,'effective-energy-window','有效理论先选能量窗',
    '蓝色能级代表保留的低能空间，灰色能级代表被消去的高能空间。竖向距离只说明能标分离，并非特定材料的测量谱；探测能量与热能都需相对高能隙足够小。',
    '若温度升高到高能隙附近，图中哪一部分不能再被忽略？','scales',scales)

def fourier(c):
    c.heading(360,38,'同一个 Fourier 模式：位置变，相位按固定步长转')
    xs=[80+80*j for j in range(8)]
    c.line(55,195,665,195,LINE,3)
    for j,x in enumerate(xs):
        c.circle(x,195,5,INK)
        c.circle(x,125,28,'none',LINE)
        c.arrow(x,125,x+24*cos(j*pi/2),125-24*sin(j*pi/2),BLUE,3)
        c.text(x,235,f'j={j}',size=20)
    c.bracket(xs[0],xs[1],275,'a')
    c.text(460,285,'每跨一格：相位增加 ka',GREEN,22)
    c.note('相位箭头不是原子的运动轨迹；绕环仍要满足周期条件')
add('01-math',2,'fourier-phase-lattice','从格点上的相位看 Fourier 模式',
    '每个圆内箭头表示同一模式在该格点的复相位，例图每格增加 π/2。相位箭头不是位移矢量；一套允许波矢模式构成离散正交基。',
    '走过四个格点后相位如何变化？为什么有限周期链不能任取 k？','fourier',fourier)

def fermions(c):
    for x,title in ((190,'同一完整单粒子态'),(535,'同一空间轨道，不同自旋')):
        c.heading(x,48,title)
        c.line(x-100,205,x+100,205,INK,3)
    c.spin(170,160,pi/2,BLUE,48);c.spin(210,160,pi/2,BLUE,48)
    c.line(140,245,240,285,RED,5);c.line(240,245,140,285,RED,5)
    c.text(190,315,'重复同一模：禁止',RED,21)
    c.spin(510,160,pi/2,BLUE,48);c.spin(560,160,-pi/2,RED,48)
    c.text(535,265,'↑ 与 ↓ 是两个不同的模',GREEN,21)
    c.note('Pauli 排除作用于完整的空间、轨道和自旋标签',365)
add('02-quantum',3,'pauli-complete-state','同一轨道和同一完整态不是一回事',
    '左侧试图把两个相同自旋的电子放入同一个完整单粒子模，反对称态为零；右侧同一空间轨道的两个不同自旋模可各有一只电子。图仅展示统计许可，不指定它们的相互作用能量。',
    '右侧的双占据为何不违反 Pauli 原理？加入排斥能后，允许与容易发生有何区别？','spin',fermions)

def occupation(c):
    for x,title in ((190,'Fermi 模：n=0 或 1'),(535,'Bose 模：n=0,1,2,…')):
        c.heading(x,48,title)
        c.arrow(x-115,300,x-115,90,MUTED)
        for y in (120,190,260):c.line(x-65,y,x+85,y,LINE,3)
    c.circle(190,260,11,BLUE);c.circle(190,190,11,BLUE)
    for x in (510,535,560):c.circle(x,260,10,RED)
    for x in (522,548):c.circle(x,190,10,RED)
    c.text(190,315,'同一个模不叠放',BLUE,21)
    c.text(535,315,'同一个模可以多占据',RED,21)
    c.note('这是一组允许的占据数示例，不是平均热分布',365)
add('03-statistics',2,'fermi-bose-occupation','统计先规定每个模式能放多少粒子',
    '横线代表不同单粒子能级，圆点代表一种可能的占据构型。Fermi 每个完整模最多一粒子，Bose 同模可有多个；热平衡的平均占据还需使用分布函数，不能把圆点数当本图计算的热平均。',
    '为什么 Bose 平均激发数可以大于 1，而 Fermi 单模平均占据不能？','occupation',occupation)
