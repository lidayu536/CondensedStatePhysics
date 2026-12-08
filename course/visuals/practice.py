"""Experimental inference and controlled numerical comparison."""
from . import add
from .primitives import *

def arrhenius_axes(c):
    c.heading(175,38,'原始温度坐标');c.heading(540,38,'倒温度坐标')
    c.arrow(65,290,300,290);c.arrow(65,290,65,85)
    c.text(315,292,'T');c.text(50,70,'ρ')
    c.path('M 90 100 C 115 220 170 265 280 270',BLUE,4)
    c.arrow(333,180,392,180,GREEN,4)
    c.arrow(435,290,665,290);c.arrow(435,290,435,85)
    c.text(660,324,'1/T');c.text(429,66,'ln ρ')
    c.line(460,265,640,110,BLUE,4)
    c.line(510,222,610,222,MUTED,2,'5 5');c.line(610,222,610,136,MUTED,2,'5 5')
    c.text(585,260,'斜率 ∝ 激活能',GREEN)
    c.note('直线关系依赖激活模型；图中曲线不是实验数据，且须检查前因子',365)
add('23-experiments',2,'activation-coordinate-transform','用坐标变换检验激活型电阻',
    '左图示意随温度升高而下降的激活型电阻；取对数并改用 1/T 横轴后，简单激活模型给出直线。图形是模型关系的草图，不是拟合数据；斜率对应 Δ 还是 Δ/2，必须先说明激发和电阻的模型。',
    '如果 ln ρ 对 1/T 只有很窄的一段近似线性，能否据此断言存在唯一恒定能隙？','activation',arrhenius_axes)

def length_control(c):
    c.heading(360,35,'保持 t₁/t₂ 与切口相同，只改变链长')
    for xs,y,name in (([190,245,310,365,430,485],140,'较短链'),([110,165,220,275,330,385,440,495,550,605],265,'较长链')):
        c.text(60,y-45,name,anchor='start')
        chain(c,xs,y,weak=True)
        for x in (xs[0],xs[-1]):c.circle(x,y,24,'none',GREEN,3)
        c.path(f'M {xs[0]} {y-5} Q 360 {y-115} {xs[-1]} {y-5}',GREEN,3,dash='7 6')
    c.text(360,65,'两端的重叠更显著',GREEN);c.text(360,190,'两端的重叠更弱',GREEN)
    c.note('端态指数局域时，增大长度降低端点杂化；弧线只表示重叠关系',365)
add('24-projects',4,'controlled-ssh-length-comparison','用受控比较分离长度效应与参数效应',
    '两条开链都以胞内弱键开始和结束，并保持相同跃迁比，仅长度不同。绿色圆圈标记端点自由度，虚弧表示端态之间的有限尺寸重叠，弧的高度没有定量意义；只有在端态存在且足够局域时才可据此预期杂化随长度减小。',
    '比较端态劈裂时，除了链长，还必须固定哪些参数和边界约定？','sshscan',length_control)
