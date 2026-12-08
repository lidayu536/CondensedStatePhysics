from math import pi,cos,sin
from . import add
from .primitives import *

def fermi_surface(c):
    cx=230;cy=190
    c.circle(cx,cy,122,'#286aa815',BLUE,3);c.circle(cx,cy,108,'none',RED,12)
    c.arrow(80,cy,395,cy,MUTED,2);c.arrow(cx,325,cx,40,MUTED,2)
    c.text(400,215,'kx',size=20);c.text(255,45,'ky',size=20)
    c.arrow(cx,cy,cx+87,cy-87,GREEN,3);c.text(cx+35,cy-60,'kF',GREEN)
    c.text(530,105,'内部：多数态已占据',BLUE,21)
    c.text(530,185,'球面附近：热重排',RED,21)
    c.text(530,265,'外部：多数态未占据',MUTED,21)
    c.note('三维费米球的二维截面；红环只示意低温热窗口')
add('08-fermi-gas',2,'fermi-sphere-thermal-shell','低温热重排主要发生在费米面附近',
    '图是三维费米球的一张截面。蓝色内部表示零温占据区，红环强调有限低温时发生明显占据重排的窄能窗；红环宽度未按任何实际材料参数定量缩放。',
    '为什么只有一小部分电子的占据改变，却仍能形成金属电流？','sommerfeld',fermi_surface)

def bragg_mixing(c):
    c.heading(360,38,'周期势只耦合相差倒格矢的平面波分量')
    for x,name in ((180,'|k⟩'),(540,'|k−G⟩')):
        c.rect(x-105,105,210,145,PALE,LINE,10)
        for j in range(6):
            xx=x-80+j*30;c.line(xx,128,xx,222,BLUE,2)
        c.text(x,280,name,BLUE,24)
    c.arrow(295,153,425,153,RED,4);c.arrow(425,205,295,205,RED,4)
    c.text(360,117,'VG',RED,24)
    c.text(360,250,'简并附近显著混合',GREEN,21)
    c.note('实空间的周期性，决定倒空间可连接的动量差')
add('09-bloch',1,'bragg-plane-wave-coupling','Bragg 开隙来自两个分量的混合',
    '两个框表示动量相差 G 的平面波基态，红箭头表示周期势的 Fourier 矩阵元。框内竖线仅代表周期波形，不是计算的电子密度。两裸态接近等能时，非零耦合会形成新的叠加本征态。',
    '若这一 Fourier 分量因结构因子为零，能否仅凭折叠能带图就断言开隙？','gap',bragg_mixing)

def hopping(c):
    xs=[100,230,360,490,620]
    for x in xs:c.ellipse(x,180,70,48,'#286aa812',BLUE)
    for j,x in enumerate(xs):
        c.circle(x,180,8,INK);c.text(x,264,f'|{j+1}⟩',size=22)
        if j<4:
            c.arrow(x+25,110,x+105,110,GREEN,3)
            c.text(x+65,82,'−t',GREEN,22)
    c.heading(360,35,'局域轨道是基底，跃迁矩阵连接相邻轨道')
    c.bracket(100,230,310,'晶格间距 a')
    c.text(515,315,'轨道不等于一条经典小球轨迹',MUTED,20)
    c.note('画出的椭圆是轨道范围的示意，不是材料波函数等值面',365)
add('10-tight-binding',0,'localized-orbital-hopping','先选轨道，再写轨道之间的矩阵元',
    '椭圆代表格点附近的局域轨道范围，连箭头表示最近邻跃迁矩阵元 −t。轨道形状是示意，教程模型只保留所选基底中的矩阵元；电子态可同时叠加多个轨道。',
    '把同样的局域轨道按 eⁱkja 加权叠加后，为什么能得到遍历整条链的 Bloch 态？','projection',hopping)

def bandgaps(c):
    for x,title,direct in ((180,'直接隙',True),(535,'间接隙',False)):
        c.heading(x,40,title)
        c.arrow(x-135,300,x-135,75,MUTED,2);c.arrow(x-145,300,x+145,300,MUTED,2)
        c.text(x+145,330,'k',size=20)
        c.path(f'M{x-100} 275 Q{x} 155 {x+100} 275',BLUE,3)
        offset=0 if direct else 55
        c.path(f'M{x-100+offset} 90 Q{x+offset} 190 {x+100+offset} 90',RED,3)
        # Valence maximum at x; conduction minimum at x+offset.
        c.arrow(x,215,x+offset,140,GREEN,3)
        if not direct:
            c.line(x,215,x,300,LINE,2,'5 5');c.line(x+offset,140,x+offset,300,LINE,2,'5 5')
            c.bracket(x,x+offset,305,'动量差')
        else:c.text(x+36,185,'Eg',GREEN,21)
    c.note('能带形状只示意极值位置；光子通常难以独自补足间接隙动量',365)
add('11-semiconductors',1,'direct-indirect-bandgap','比较带边能量，也要比较带边动量',
    '蓝色价带的最高点与红色导带的最低点在左图对齐、右图错开。曲线是概念示意，不是特定材料能带；箭头强调带边间的能量与动量差，间接跃迁一般还需声子等协助。',
    '一份光学吸收阈值与电输运激活能为什么未必对应同一条跃迁？','holes',bandgaps)

def transport(c):
    for x,y in ((155,120),(285,235),(415,110),(565,220),(620,105)):c.circle(x,y,12,PALE,LINE)
    pts=[(625,155),(560,145),(485,205),(400,170),(325,195),(245,135),(160,180),(85,160)]
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):c.arrow(x1,y1,x2,y2,BLUE,3)
    c.heading(360,38,'频繁散射中，非平衡占据留下很小的净漂移')
    c.arrow(160,290,340,290,RED,4);c.text(250,320,'电场 E',RED,21)
    c.arrow(580,290,400,290,GREEN,4);c.text(490,320,'电子平均漂移',GREEN,21)
    c.note('折线仅示意散射过程；漂移速度不等于单个电子的费米速度',365)
add('12-transport',2,'scattering-and-drift','路径很曲折，净电流来自小的不对称',
    '折线示意电子在杂质等散射源之间传播，不是本教程积分出的轨迹。负电子平均漂移方向与电场相反；净漂移是占据不对称的小量，不能把每个电子的高速运动直接当电流。',
    '若保持载流子密度不变而散射更频繁，平均自由程与直流电导率分别怎样改变？','drude',transport)
