"""Causality, interference, geometry, defects and finite-basis numerics."""
from math import sin,cos,pi
from . import add
from .primitives import *

def causal_response(c):
    c.rect(290,80,335,210,PALE,'none',10)
    c.arrow(75,260,650,260);c.text(658,293,'t')
    c.line(290,75,290,285,GREEN,3,'7 6');c.circle(290,260,8,GREEN)
    c.arrow(290,245,290,115,RED,5);c.text(248,105,'扰动',RED);c.text(290,304,'t′',GREEN)
    c.line(85,210,280,210,BLUE,4)
    pts=' '.join(f'{x},{210-70*sin((x-290)/37)*__import__("math").exp(-(x-290)/210)}' for x in range(290,621,3))
    c.raw(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="4"/>')
    c.text(170,170,'尚未施加扰动',MUTED);c.text(480,100,'因果响应区域',GREEN)
    c.text(460,320,'t > t′ 才可能产生响应')
    c.note('曲线仅画出“先扰动、后响应”的时序，不代表某个系统的数值解',365)
add('18-response',0,'retarded-causal-timeline','推迟响应只出现在扰动之后',
    '竖虚线标记施加扰动的时刻 t′，右侧阴影是允许响应的区域。曲线的振荡和衰减只用于说明时序；它不是 Kubo 公式的计算结果，也没有给定实际时间尺度。',
    '若把扰动改到更晚时刻，响应曲线的最早起点必须怎样移动？','kubo',causal_response)

def interference_loop(c):
    sites=[(175,180),(280,90),(465,100),(560,210),(385,290)]
    for x,y in sites:c.circle(x,y,16,PALE,MUTED);c.circle(x,y,5,MUTED)
    path='M 175 180 Q 210 100 280 90 Q 390 45 465 100 Q 560 125 560 210 Q 520 285 385 290 Q 245 310 175 180'
    c.path(path,BLUE,5)
    c.arrow(302,73,362,70,BLUE,4);c.arrow(530,250,490,274,BLUE,4)
    c.arrow(452,302,395,309,RED,4);c.arrow(222,125,193,159,RED,4)
    c.arrow(55,180,145,180,GREEN,4);c.text(85,142,'入射',GREEN)
    c.arrow(145,205,55,205,RED,4);c.text(90,240,'返回',RED)
    c.text(650,110,'路径',BLUE);c.text(650,145,'及其',MUTED);c.text(650,180,'反向路径',RED)
    c.note('相干且满足时间反演对称时，两条返回振幅可以相长干涉',360)
add('19-disorder',2,'time-reversed-scattering-loop','散射闭合路径与它的时间反向伙伴',
    '灰点表示散射中心；蓝、红箭头沿同一闭合路径反向行进，表示两条量子传播振幅。图用于解释弱局域化的返回干涉，不是电子被同时观测到的两条经典轨迹；破坏相干或时间反演对称会改变这一干涉。',
    '若磁通使两条路径积累不同相位，原来的返回增强会怎样变化？','interference',interference_loop)

def berry_loop(c):
    c.arrow(100,295,630,295);c.arrow(100,295,100,55)
    c.text(648,296,'R₁');c.text(100,38,'R₂')
    c.path('M 230 205 C 165 120 285 60 420 100 C 555 140 570 250 425 255 C 325 280 265 245 230 205 Z',GREEN,4)
    c.arrow(464,111,510,143,GREEN,4)
    for x,y,a in ((230,205,pi/6),(330,94,pi/2),(521,190,pi),(415,256,5*pi/4)):
        c.circle(x,y,27,PALE,LINE);c.spin(x,y,a,BLUE,35)
    c.text(350,176,'闭合参数回路',GREEN,size=24)
    c.text(350,210,'局部本征态 |u(R)⟩')
    c.note('蓝箭头仅标记态的相位选择；Berry 相位来自整条回路的相位拼接',360)
add('20-topology',0,'berry-parameter-loop','沿参数回路平行比较本征态',
    '绿色曲线位于外部参数 R₁、R₂ 的空间，而非粒子真实运动空间。蓝色小箭头象征各点本征态的局部相位选择，不表示自旋；可观测的几何相位由闭合回路上的连续比较得到。',
    '把每个点的本征态各乘一个不同相位，为什么闭合回路的 Berry 相位仍有规范不变量？','berry',berry_loop)

def vortex_pair(c):
    c.heading(190,42,'涡旋');c.heading(530,42,'反涡旋')
    vortex(c,190,175,1,80);vortex(c,530,175,-1,80)
    c.note('箭头是局域平面序参量的方向，不是粒子速度；圆周用于计数绕数',365)
add('21-low-dimensional',2,'vortex-antivortex-directions','比较正、负绕数的序参量纹理',
    '沿圆周逆时针观察平面方向，正涡旋的方向角净增 2π，反涡旋净减 2π。箭头代表相位或平面自旋方向，绝非流体速度矢量；圆周大小与核的尺度只是示意。',
    '为什么局部转动每根箭头一小角，通常不能把 q = 1 连续改成 q = 0？','vortex',vortex_pair)

def finite_basis(c):
    states=[('↑↑',BLUE),('↑↓',GREEN),('↓↑',GREEN),('↓↓',RED)]
    for i,(s,color) in enumerate(states):
        x=110+i*165;c.rect(x-65,50,130,65,PALE,color,8);c.text(x,82,'|'+s+'⟩',color,size=26)
    c.text(360,145,'同一基底次序用于行与列')
    for row in range(4):
        for col in range(4):
            x=265+col*47;y=195+row*35
            active=(row==col or row in (1,2) and col in (1,2))
            c.rect(x,y,43,31,GREEN if row in (1,2) and col in (1,2) else BLUE if active else PALE,'none',3)
    c.line(252,193,252,337,INK,3);c.line(467,193,467,337,INK,3)
    c.text(180,265,'H =',size=26)
    c.text(570,237,'固定总 Sᶻ = 0',GREEN);c.text(570,274,'取中间的 2 × 2 块',GREEN)
    c.note('仅当 [H, Sᶻ总] = 0 时，才能独立求解这个守恒扇区',365)
add('22-numerics',0,'conserved-sector-matrix','从基态列表读出矩阵的守恒分块',
    '四个框固定两自旋基底的次序，下面色块只表示允许非零的位置。若总 Sᶻ 守恒，|↑↓⟩、|↓↑⟩ 组成独立二维扇区；矩阵中的颜色不代表具体数值或本征能量。',
    '若加入单自旋 Sˣ 场，为什么只保留中间二维块一般不再正确？','matrix',finite_basis)
