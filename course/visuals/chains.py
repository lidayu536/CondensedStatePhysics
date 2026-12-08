"""Distinct local degrees of freedom and boundary conventions in 1D models."""
from math import pi
from . import add
from .primitives import *

def transfer_ring(c):
    pts=[(180,105),(360,70),(540,105),(540,265),(360,300),(180,265)]
    spins=[1,1,-1,-1,1,-1]
    for i,(x,y) in enumerate(pts):
        xx,yy=pts[(i+1)%6];c.line(x,y,xx,yy,LINE,4)
    for (x,y),s in zip(pts,spins):
        c.circle(x,y,25,PALE,'none');c.spin(x,y,s*pi/2,BLUE if s==1 else RED,37)
    c.line(180,105,360,70,GREEN,7);c.circle(180,105,27,'none',GREEN);c.circle(360,70,27,'none',GREEN)
    c.text(95,70,'sⱼ');c.text(380,34,'sⱼ₊₁')
    c.rect(246,150,230,85,'#ffffff',GREEN,10)
    c.text(360,177,'局域键权重',GREEN,size=23);c.text(360,211,'T(sⱼ, sⱼ₊₁)',GREEN,size=23)
    c.note('把场能的一半分给每条相邻键，环上连乘再对重复指标求和',365)
add('25-ising-transfer',1,'ising-transfer-ring-bond','转移矩阵把整条环的权重拆成相邻键',
    '环上的箭头是经典 Ising 变量 s = ±1；绿色键只依赖两端自旋。把每个格点的场能分给左右键各一半后，所有键权重的乘积恰好恢复全系统 Boltzmann 权重。图中的自旋组态仅为示例。',
    '如果把每个格点的全部场能同时写入左右两条键，会在哪一步重复计数？','transfer',transfer_ring)

def transverse_field(c):
    xs=[145,290,435,580]
    c.heading(360,35,'σᶻ 相互作用与 σˣ 横场不对易')
    for a,b in zip(xs,xs[1:]):c.line(a,170,b,170,GREEN,6);c.text((a+b)/2,130,'−J',GREEN)
    for x in xs:
        c.circle(x,170,26,PALE,'none');c.spin(x,170,pi/2,BLUE,55)
        c.arrow(x-35,250,x+35,250,RED,4)
    c.text(360,305,'横场沿 x：在 σᶻ 基底中翻转 ↑ 与 ↓',RED)
    c.text(360,80,'沿 z 排列的铁磁倾向',BLUE)
    c.note('箭头表示算符轴与基底态；不能把量子基态当成确定方向的经典自旋',365)
add('26-transverse-ising',0,'longitudinal-bond-transverse-field','分清相互作用轴与横场轴',
    '绿色键代表 −J σᶻⱼσᶻⱼ₊₁，蓝色箭头标示 σᶻ 基底中的上态，红色横向箭头代表 −h σˣ。σˣ 会混合两个 σᶻ 基态，因此实际基态通常是叠加态；图不是量子态的精确 Bloch 矢量分布。',
    '在 h = 0 与 J = 0 两个极限，分别用哪个轴的本征态描述基态最直接？','order',transverse_field)

def spin_exchange(c):
    for left in (100,465):
        c.line(left,170,left+150,170,LINE,5)
        for x in (left,left+150):c.circle(x,170,24,PALE,'none')
    c.spin(100,170,pi/2,BLUE,52);c.spin(250,170,-pi/2,RED,52)
    c.spin(465,170,-pi/2,RED,52);c.spin(615,170,pi/2,BLUE,52)
    c.arrow(300,153,415,153,GREEN,4);c.arrow(415,189,300,189,GREEN,4)
    c.text(357,119,'J/2',GREEN,size=25)
    c.text(175,250,'|↑↓⟩',size=26);c.text(540,250,'|↓↑⟩',size=26)
    c.text(360,60,'横向交换只互换两种反平行组态',size=24)
    c.note('S = σ/2 约定下，J(SˣSˣ + SʸSʸ) 的交换矩阵元是 J/2',365)
add('27-spin-chains',1,'transverse-spin-exchange','从两自旋翻转看见非对角矩阵元',
    '两端图分别是同一总 Sᶻ = 0 扇区的两个基态。绿色双向箭头代表 Hamiltonian 的矩阵元，不是有确定持续时间的演化；采用 S = σ/2 时，横向交换的非对角元为 J/2，纵向项再提供对角能量。',
    '将两个反平行基态相加或相减后，哪一种组合在反铁磁各向同性交换下能量更低？','twospins',spin_exchange)

def ssh_cut(c):
    xs=[95,165,275,345,455,525,635,705]
    # Keep the last cell within a visible open-chain boundary.
    xs=[85,150,260,325,435,500,610,675]
    c.heading(360,36,'固定晶胞与切口后，讨论端态才有意义')
    for i in range(4):
        c.rect(xs[2*i]-28,95,121,155,PALE,LINE,10)
        c.text((xs[2*i]+xs[2*i+1])/2,286,f'晶胞 {i+1}',size=20)
    for i in range(7):
        color=RED if i%2==0 else GREEN
        c.line(xs[i],170,xs[i+1],170,color,3 if i%2==0 else 8)
        c.text((xs[i]+xs[i+1])/2,130,'t₁' if i%2==0 else 't₂',color)
    for i,x in enumerate(xs):c.site(x,170,'A' if i%2==0 else 'B',BLUE if i%2==0 else RED,11)
    c.circle(xs[0],170,24,'none',GREEN,3);c.circle(xs[-1],170,24,'none',GREEN,3)
    c.note('t₂ > t₁、无胞内势差时：强键配对内部自由度，端点留下局域态',365)
add('28-ssh-boundaries',0,'fixed-cell-open-cut','SSH 的端点由实际切断哪条键决定',
    '灰框固定每个晶胞的 A、B 标记。图中开链保留胞内 t₁ 弱键、胞间 t₂ 强键，并在两端切断胞间键。绿色圆圈提示强二聚化极限的未配对端点；一般参数下端态向体内指数延伸，不能只看单个端点圆圈。',
    '若仍保持同一套 A、B 晶胞标记，却改在弱键处切链，端点强键配对关系会怎样改变？','zero',ssh_cut)

def majorana_pairing(c):
    xs=[90,225,360,495,630]
    c.heading(360,32,'μ = 0，Δ = t：相邻格点的 Majorana 配对')
    for j,x in enumerate(xs):
        c.rect(x-48,88,96,178,PALE,LINE,9)
        c.circle(x,125,13,BLUE);c.circle(x,225,13,GREEN)
        c.text(x-31,125,f'a{j+1}',anchor='end',size=20)
        c.text(x+31,225,f'b{j+1}',anchor='start',size=20)
        c.text(x,294,f'格点 {j+1}',size=20)
    for i in range(4):
        c.line(xs[i]+14,134,xs[i+1]-14,216,GREEN,6)
    c.circle(xs[0],225,26,'none',RED,4);c.circle(xs[-1],125,26,'none',RED,4)
    c.text(95,331,'b₁ 未配对',RED);c.text(615,72,'aL 未配对',RED)
    c.note('本教程约定 H = −it Σ aⱼ bⱼ₊₁；红圈是两个分离的边界自由度',365)
add('29-kitaev-chain',3,'majorana-intercell-pairing','一格点的两个 Majorana 改与邻居配对',
    '每个灰框是一个物理费米格点，上下两点为 aⱼ、bⱼ。按本教程 Hamiltonian 的符号约定，在 μ = 0、Δ = t 时绿色斜线连接 aⱼ 与 bⱼ₊₁，因而 b₁ 和 aL 未配对。两端合起来才组成一个非局域复费米自由度；图中的点不是两个独立电子。',
    '若加上胞内 aⱼbⱼ 配对，为什么必须重新分析边界模，而不能只按红圈数数？','majorana',majorana_pairing)

def hubbard_dimer(c):
    c.heading(360,35,'两格点半填充：单占据单态与双占据态混合')
    c.line(90,260,275,260,BLUE,5);c.text(180,295,'|S⟩，能量 0',BLUE)
    c.line(445,105,640,105,RED,5);c.text(540,70,'|D₊⟩，能量 U',RED)
    c.arrow(285,246,435,124,GREEN,4);c.arrow(435,148,285,270,GREEN,4)
    c.text(325,165,'−2t',GREEN,size=25)
    c.rect(60,70,235,95,PALE,LINE,9)
    c.text(178,100,'三重态：能量 0',MUTED)
    c.text(178,137,'独立子空间，不混合',MUTED)
    c.text(525,246,'本征态混合后',size=22);c.text(525,281,'单态能量降低',GREEN,size=22)
    c.note('选择 |D₊⟩ 相位使非对角元为 −2t；能级位置仅示意 U > 0',365)
add('30-hubbard-chain',1,'hubbard-dimer-singlet-mixing','把超交换的虚过程写成实际的两态混合',
    '能级线只展示两格点模型的块结构：单占据自旋单态 |S⟩ 与对称双占据态 |D₊⟩ 通过 −2t 混合，三重态因 Pauli 限制不混合。线段的纵向间距不是数值计算结果；U 远大于 t 时，低能单态的下移才可展开成超交换尺度。',
    '若 U 不再远大于 t，为什么使用完整的两态本征值比仅保留 4t²/U 更可靠？','dimer',hubbard_dimer)
