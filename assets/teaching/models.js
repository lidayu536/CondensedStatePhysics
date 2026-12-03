/* Small, deterministic teaching models. Formal simulations live in simulations/. */
(function(scope){
  'use strict';
  const pi=Math.PI,kB=8.617333262145e-5;
  const f=(x,n=5)=>Number.isInteger(x)?String(x):Math.abs(x)>0&&Math.abs(x)<.0001?x.toExponential(3):Number(x.toFixed(n)).toString();
  const points=(lo,hi,fn,n=161)=>Array.from({length:n},(_,i)=>{const x=lo+(hi-lo)*i/(n-1);return[x,fn(x)];});
  const curve=(label,values)=>({label,points:values});
  const knob=(key,label,min,max,step,value)=>({key,label,min,max,step,value});
  const registry={};
  function add(topic,title,controls,predict,note,calculate){registry[topic]={title,controls,predict,note,calculate};}
  function result(series,xlabel,ylabel,readout,rows,markers=[],extra={}){return{series,xlabel,ylabel,readout,rows,markers,...extra};}
  const rows=(...items)=>items;
  const ssh=(k,r,delta=0)=>Math.sqrt(Math.max(0,1+r*r+2*r*Math.cos(k)+delta*delta));
  const qwzC=m=>[-2,0,2].some(x=>Math.abs(m-x)<1e-9)?null:m<-2||m>2?0:m<0?1:-1;
  const qwzGap=m=>2*Math.min(Math.abs(m+2),Math.abs(m),Math.abs(m-2));
  function kitaevGap(mu,delta,t=1){const a=4*(t*t-delta*delta);const c=a>0?Math.max(-1,Math.min(1,-2*mu*t/a)):1;return Math.sqrt(Math.max(0,Math.min((mu+2*t)**2,(mu-2*t)**2,(mu+2*t*c)**2+4*delta*delta*(1-c*c))));}
  add('00-orientation','能量尺度与相对热权重',[knob('T','温度 T / K',10,1000,10,300),knob('E','激发能 E / eV',.02,1,.02,.1)],'温度翻倍后，高能激发的相对热权重会怎样变化？','两个已指定能级的相对 Boltzmann 权重；不是电子实际占据，不含态密度或化学势。',v=>result(
    [curve('exp(−E/kBT)',points(10,1000,T=>Math.exp(-v.E/(kB*T))))],'T / K','相对热权重',`E/(kBT)=${f(v.E/(kB*v.T))}；相对权重=${f(Math.exp(-v.E/(kB*v.T)))}。`,rows(['kBT',f(kB*v.T),'eV'],['E/(kBT)',f(v.E/(kB*v.T)),'无量纲']),[[v.T,Math.exp(-v.E/(kB*v.T))]]));
  add('01-math','在离散格点上数独立波形',[knob('N','格点数 N',4,24,1,8),knob('m','动量编号 m',0,24,1,1)],'m 增加 N 后，格点上的波形会不会改变？','每胞一个无自旋自由度；图画归一化复平面波的实部，完整态还包含虚部。',v=>result(
    [curve('Re ψj',points(0,v.N-1,j=>Math.cos(2*pi*v.m*j/v.N)/Math.sqrt(v.N),v.N))],'格点 j','Re ψj',`m=${v.m} 与 m+N=${v.m+v.N} 给相同格点相位；独立 k 共 ${v.N} 个。`,rows(['独立动量数',String(v.N),'每个布里渊区'],['Δ(ka)',f(2*pi/v.N),'弧度'],['m mod N',String(v.m%v.N),'等价编号'])));
  const avoided=v=>result([curve('E+',points(-1,1,x=>Math.sqrt(x*x/4+v.v*v.v))),curve('E−',points(-1,1,x=>-Math.sqrt(x*x/4+v.v*v.v)))],'失谐 δ / eV','E−E₀ / eV',`最小间隔 2|v|=${f(2*v.v)} eV；当前 δ 处间隔=${f(Math.sqrt(v.d*v.d+4*v.v*v.v))} eV。`,rows(['上分支',f(Math.sqrt(v.d*v.d/4+v.v*v.v)),'eV'],['下分支',f(-Math.sqrt(v.d*v.d/4+v.v*v.v)),'eV']),[[v.d,Math.sqrt(v.d*v.d/4+v.v*v.v)],[v.d,-Math.sqrt(v.d*v.d/4+v.v*v.v)]]);
  add('02-quantum','耦合怎样把交叉变成反交叉',[knob('v','耦合 |v| / eV',0,.4,.01,.1),knob('d','失谐 δ / eV',-1,1,.02,0)],'如果 v 加倍，最小间隔会增加几倍？','二维厄米矩阵的精确本征值，零点 E₀；不是多能级系统的通用近似。',avoided);
  add('03-statistics','相同能标，Bose 与 Fermi 怎么不同',[knob('x','x=能量差/(kBT)',.1,5,.1,1)],'x=1 时两个平均占据哪个更大？','Fermi 横轴是 (ε−μ)/kBT；平衡声子 Bose 横轴是 ℏω/kBT，μph=0。',v=>result(
    [curve('Fermi：1/(exp x+1)',points(.1,5,x=>1/(Math.exp(x)+1))),curve('Bose：1/(exp x−1)',points(.1,5,x=>1/(Math.exp(x)-1)))],'x','平均占据',`x=${f(v.x)}：Fermi=${f(1/(Math.exp(v.x)+1))}；Bose=${f(1/(Math.exp(v.x)-1))}。Bose 平均数可以大于 1。`,rows(['Fermi',f(1/(Math.exp(v.x)+1)),'每态至多一个费米子'],['Bose',f(1/(Math.exp(v.x)-1)),'一个模式可有多个激发']),[[v.x,1/(Math.exp(v.x)+1)],[v.x,1/(Math.exp(v.x)-1)]]));
  add('04-crystals','从基元数到全部位移自由度',[knob('N','原胞数 N',1,12,1,4),knob('r','每胞原子数 r',1,6,1,2),knob('d','位移分量 d',1,3,1,3)],'原胞数加倍和基元数加倍，各自怎样改变总模式数？','只做自由度计数；N 个独立 k，每 k 有 dr 个位移模式，不指定某种晶体的频率。',v=>result(
    [curve('数量',[[0,v.N*v.r],[1,v.d*v.r],[2,v.N*v.r*v.d]])],'计数对象','数量',`原子数=${v.N*v.r}；每 k 模式=${v.d*v.r}；总位移自由度=${v.N*v.r*v.d}。`,rows(['N×r',String(v.N*v.r),'原子'],['d×r',String(v.d*v.r),'每 k 模式'],['N×d×r',String(v.N*v.d*v.r),'总模式']),[],{bars:true,xticks:[[0,'原子数'],[1,'每 k 模式'],[2,'总模式']]}));
  add('05-reciprocal','有限链的衍射主峰',[knob('N','散射中心 N',2,40,1,10)],'N 增大，归一化峰高与最近零点距离分别怎样变？','等距、等强、相干散射，强度除以 N²；横轴 qa，最近零点距离不是 FWHM。',v=>result(
    [curve('I/N²',points(-pi,pi,q=>{const den=Math.sin(q/2);return Math.abs(den)<1e-12?1:(Math.sin(v.N*q/2)/(v.N*den))**2;},401))],'qa','I/N²',`主峰为 1；最近零点 |qa|=2π/N=${f(2*pi/v.N)}。`,rows(['N',String(v.N),'相干中心'],['中心到最近零点',f(2*pi/v.N),'qa']),[[0,1],[2*pi/v.N,0]]));
  add('06-vibrations','三维振动分支怎么数',[knob('r','每胞原子数 r',1,8,1,4)],'每胞从一个原子变成四个，声学支会变成十二条吗？','理想自由三维晶体的分支计数；三条整体平移声学支，其余为光学。',v=>result(
    [curve('分支数',[[0,3],[1,3*v.r-3],[2,3*v.r]])],'分支类别','条数',`声学 3 条，光学 ${3*v.r-3} 条，总计 ${3*v.r} 条。`,rows(['声学','3','整体平移'],['光学',String(3*v.r-3),'相对位移'],['总数',String(3*v.r),'3r']),[],{bars:true,xticks:[[0,'声学'],[1,'光学'],[2,'总数']]}));
  add('07-phonons','维数怎样改变低温幂律',[knob('d','维数 d',1,3,1,3),knob('r','温度比 T/Θ',.01,.1,.01,.04)],'温度加倍，d=1、2、3 时热容各乘几倍？','线性色散低温渐近 C/A=(T/Θ)^d；A 是依模型而定的系数，不把不同维度系数当成相同材料。',v=>result(
    [curve(`斜率 d=${v.d}`,points(Math.log(.01),Math.log(.1),x=>v.d*x))],'ln(T/Θ)','ln(C/A)',`温度加倍时 C 比值=${2**v.d}；当前 C/A=${f(v.r**v.d)}。`,rows(['d',String(v.d),'对数斜率'],['T/Θ',f(v.r),'低温比'],['C(2T)/C(T)',String(2**v.d),'仍在低温区时']),[[Math.log(v.r),v.d*Math.log(v.r)]]));
  add('08-fermi-gas','费米球：密度与能量不是线性关系',[knob('n','密度比 n/n₀',.1,10,.1,8)],'密度增大八倍，曲线上的能量比是多少？','三维、抛物色散、固定质量和简并；所有读数为相对基准的无量纲比。',v=>result(
    [curve('EF/EF₀',points(.1,10,x=>x**(2/3)))],'n/n₀','EF/EF₀',`kF/kF₀=${f(v.n**(1/3))}；EF/EF₀=${f(v.n**(2/3))}。`,rows(['动量比',f(v.n**(1/3)),'密度比的 1/3 次方'],['能量比',f(v.n**(2/3)),'动量比的平方']),[[v.n,v.n**(2/3)]]));
  add('09-bloch','区边界的二态混合',[knob('v','Fourier 系数 |V| / eV',0,.4,.01,.1),knob('d','未耦合失谐 / eV',-1,1,.02,0)],'实空间势写成 2Vcos(Gx)，矩阵耦合是 V 还是 2V？','弱周期势在区边界的两平面波截断；δ 是未耦合能量差，V 是 Fourier 系数。',avoided);
  add('10-tight-binding','半带宽和全带宽',[knob('t','跃迁 t / eV',.1,2,.1,1),knob('e','在位能 ε₀ / eV',-2,2,.1,0)],'平移 ε₀ 是否改变上下极值之间的距离？','一维最近邻、单轨道、无相互作用；E=ε₀−2tcos(ka)，正 t。',v=>result(
    [curve('E(k)',points(-pi,pi,k=>v.e-2*v.t*Math.cos(k)))],'ka','E / eV',`带底=${f(v.e-2*v.t)} eV；带顶=${f(v.e+2*v.t)} eV；全带宽=${f(4*v.t)} eV。`,rows(['半带宽',f(2*v.t),'eV'],['全带宽',f(4*v.t),'eV'],['带中心',f(v.e),'eV'])));
  add('11-semiconductors','质量作用关系的倒数曲线',[knob('n','n/ni',.1,10,.1,1)],'电子密度增大十倍，空穴会怎样变化？','固定温度、带结构和 ni，采用非简并平衡近似；两轴均除以 ni。',v=>result(
    [curve('p/ni=1/(n/ni)',points(.1,10,x=>1/x))],'n/ni','p/ni',`n/ni=${f(v.n)}，p/ni=${f(1/v.n)}；乘积恒为 1。`,rows(['电子比',f(v.n),'n/ni'],['空穴比',f(1/v.n),'p/ni'],['乘积','1','np/ni²']),[[v.n,1/v.n]]));
  add('12-transport','同一个 τ，电导率与电阻率方向相反',[knob('r','弛豫时间比 τ/τ₀',.2,5,.1,1)],'τ 加倍时，哪条曲线上升、哪条下降？','单带 Drude，n、m 和几何固定；相对比值避免混用 S/m 与 Ω·m。',v=>result(
    [curve('σ/σ₀',points(.2,5,x=>x)),curve('ρ/ρ₀',points(.2,5,x=>1/x))],'τ/τ₀','相对比值',`σ/σ₀=${f(v.r)}；ρ/ρ₀=${f(1/v.r)}。`,rows(['σ/σ₀',f(v.r),'正比于 τ'],['ρ/ρ₀',f(1/v.r),'反比于 τ']),[[v.r,v.r],[v.r,1/v.r]]));
  add('13-second-quantization','单格点 Fock 态逐个计数',[knob('U','排斥 U',0,8,.2,4),knob('mu','化学势 μ',-1,6,.2,2)],'U=4、μ=2 时，空、单、双占据哪个最低？','两个自旋费米模式的四个局域态；画 K=H−μN，不是脱离 μ 的 H。',v=>result(
    [curve('K 态能',[[0,0],[1,-v.mu],[2,-v.mu],[3,v.U-2*v.mu]])],'局域态','K 能量',`四态能量为 0、${f(-v.mu)}、${f(-v.mu)}、${f(v.U-2*v.mu)}。同一自旋模式仍不能双占据。`,rows(['空','0','N=0'],['↑、↓',f(-v.mu),'N=1，各一态'],['↑↓',f(v.U-2*v.mu),'N=2']),[],{bars:true,xticks:[[0,'空'],[1,'↑'],[2,'↓'],[3,'↑↓']]}));
  add('14-interactions','强耦合公式何时接近精确二聚体',[knob('U','U/t',.5,20,.5,8)],'U 很大时 4t²/U 接近精确间隔；小 U 时呢？','半填充 Hubbard 二聚体，t=1；精确间隔 (√(U²+16t²)−U)/2，强耦合式只是渐近展开。',v=>{const exact=(Math.sqrt(v.U*v.U+16)-v.U)/2;return result(
    [curve('精确单重—三重间隔',points(.5,20,x=>(Math.sqrt(x*x+16)-x)/2)),curve('强耦合 4/U',points(.5,20,x=>4/x))],'U/t','间隔 / t',`精确=${f(exact)}；4/U=${f(4/v.U)}；相对误差=${f(Math.abs(4/v.U-exact)/exact*100,2)}%。`,rows(['精确间隔',f(exact),'t'],['强耦合近似',f(4/v.U),'t']),[[v.U,exact],[v.U,4/v.U]]);});
  add('15-magnetism','离散自旋的一条键',[knob('J','Ising 键 J',-2,2,.1,1),knob('T','温度 kBT',.2,4,.1,1)],'同一条键上，升温会让平行与反平行概率怎样接近？','仅两经典 Ising 自旋，H=−Js₁s₂；不是二维相变计算，也不是量子 Heisenberg 单重态。',v=>{const p=T=>1/(1+Math.exp(2*v.J/T));return result(
    [curve('反平行概率',points(.2,4,p)),curve('平行概率',points(.2,4,T=>1-p(T)))],'kBT','概率',`平行键能=${f(-v.J)}，反平行=${f(v.J)}；当前反平行概率=${f(p(v.T))}。`,rows(['自由度','±1','离散 Z₂'],['平行概率',f(1-p(v.T)),'两个构型合计'],['反平行概率',f(p(v.T)),'两个构型合计']),[[v.T,p(v.T)]]);});
  add('16-phase-transitions','先找驻点，再判断稳定',[knob('a','二次项系数 a',-2,2,.1,-1),knob('h','外场 h',-.5,.5,.05,0)],'a 从正变负，m=0 会从极小变成什么？','Landau f=am²/2+m⁴/4−hm，b=1；均匀平均场示意，不含真实临界涨落。',v=>result(
    [curve('f(m)',points(-2,2,m=>v.a*m*m/2+m**4/4-v.h*m))],'m','f',`零场时 ${v.a<0?'两个稳定极小 m=±'+f(Math.sqrt(-v.a)):v.a>0?'稳定极小 m=0':'二次项变软，需保留四次项'}；当前 h=${f(v.h)}。`,rows(['a',f(v.a),'二次项'],['h',f(v.h),'偏置 −hm'],['零场 f″(0)',f(v.a),'正为极小，负为极大'])));
  add('17-superconductivity','电压怎样变成 Josephson 频率',[knob('V','结电压 V / μV',0,20,.5,10)],'10 μV 对应 MHz 还是 GHz？','理想交流 Josephson 关系 f=2eV/h；图示普通频率 f，不是角频率 ω。',v=>result(
    [curve('fJ',points(0,20,V=>.4835978484*V))],'V / μV','f / GHz',`fJ=${f(.4835978484*v.V)} GHz；常规磁通量子 Φ₀=2.0678×10⁻¹⁵ Wb。`,rows(['电压',f(v.V),'μV'],['频率',f(.4835978484*v.V),'GHz'],['配对电荷','2e','常规超导']),[[v.V,.4835978484*v.V]]));
  add('18-response','半高全宽的两个端点',[knob('g','半高半宽 Γ / eV',.05,.8,.05,.2),knob('xi','峰心 ξ / eV',-.5,.5,.05,0)],'Γ 增大后，半高点如何移动，峰高又如何变？','归一化 Lorentz 谱线；图窗有限，但整条能轴上的积分为 1，人为 Γ 不自动等于真实散射率。',v=>{const A=E=>v.g/(pi*((E-v.xi)**2+v.g*v.g));return result(
    [curve('A(E)',points(-2,2,A,321))],'E / eV','A / eV⁻¹',`半高点 ξ±Γ=${f(v.xi-v.g)}、${f(v.xi+v.g)} eV；FWHM=${f(2*v.g)} eV。`,rows(['半宽',f(v.g),'eV'],['全宽',f(2*v.g),'eV'],['峰高',f(A(v.xi)),'eV⁻¹']),[[v.xi-v.g,A(v.xi)/2],[v.xi,A(v.xi)],[v.xi+v.g,A(v.xi)/2]]);});
  add('19-disorder','从概率条形图直接算 IPR',[knob('M','均匀参与点数 M',1,32,1,8)],'概率从 8 点分散到 16 点，IPR 增大还是减小？','固定 L=32 的构造态，前 M 点均匀；不是 Anderson 本征态仿真，不据此推断相变。',v=>result(
    [curve('pj',points(0,31,j=>j<v.M?1/v.M:0,32))],'格点 j','概率 pj',`Σpj=1；IPR=${f(1/v.M)}；有效参与点数 1/IPR=${v.M}。`,rows(['归一化','1','Σpj'],['IPR',f(1/v.M),'Σpj²'],['参与点数',String(v.M),'均匀构造态']),[],{bars:true}));
  add('20-topology','SSH 体隙与对称性破缺',[knob('r','跃迁比 t₁/t₂',.2,1.8,.05,.6),knob('delta','交错势 δ/t₂',0,.5,.05,0)],'δ=0 与 δ≠0 时，扫过 r=1 是否都必须闭隙？','无限 SSH/Rice–Mele 两带，t₂=1；非零交错势破坏原手征对称性，不再直接使用原绕数分类。',v=>result(
    [curve('E+',points(-pi,pi,k=>ssh(k,v.r,v.delta))),curve('E−',points(-pi,pi,k=>-ssh(k,v.r,v.delta)))],'k','E/t₂',`体隙=${f(2*Math.hypot(1-v.r,v.delta))}；${v.delta===0?(Math.abs(v.r-1)<1e-9?'闭隙，绕数未定义':`本约定绕数 ${v.r<1?1:0}`):'手征对称性破缺，原绕数保护不直接适用'}。`,rows(['最小正能量',f(Math.hypot(1-v.r,v.delta)),'t₂'],['两带间隙',f(2*Math.hypot(1-v.r,v.delta)),'t₂'])));
  add('21-low-dimensional','把通道逐个计入 Landauer 求和',[knob('N','自旋分辨通道数',1,8,1,3),knob('T','每通道透射 Tn',0,1,.05,1)],'已逐自旋计数以后，还要额外乘二吗？','线性响应、独立通道；为易于计数，本演示所有通道用同一透射率。',v=>result(
    [curve('每通道贡献',Array.from({length:v.N},(_,i)=>[i+1,38.74045865*v.T]))],'通道编号','电导 / μS',`G=${f(38.74045865*v.N*v.T,3)} μS；求和 ΣTn=${f(v.N*v.T)}。`,rows(['每通道',f(38.74045865*v.T),'μS'],['总通道数',String(v.N),'已经自旋分辨'],['总电导',f(38.74045865*v.N*v.T),'μS']),[],{bars:true}));
  add('22-numerics','解得精确，尺寸误差仍存在',[knob('L','开放链长度 L',2,40,2,8)],'单粒子最低能量算得很准，是否就等于无限链带底？','开放最近邻单粒子链，t=1；精确 E₀(L)=−2cos[π/(L+1)]，用于展示尺寸误差，不是多体 ED 的规模估计。',v=>result(
    [curve('E₀(L)−E∞',points(2,40,L=>2-2*Math.cos(pi/(L+1)),39))],'L','能量误差 / t',`E₀(L)=${f(-2*Math.cos(pi/(v.L+1)))}；无限带底 −2；有限尺寸差=${f(2-2*Math.cos(pi/(v.L+1)))}。`,rows(['有限 E₀',f(-2*Math.cos(pi/(v.L+1))),'t'],['无限带底','−2','t'],['尺寸差',f(2-2*Math.cos(pi/(v.L+1))),'t']),[[v.L,2-2*Math.cos(pi/(v.L+1))]]));
  add('23-experiments','斜率给激活能，机制需要另判断',[knob('Ea','激活能 Ea / eV',.02,.3,.01,.1)],'斜率变成两倍，Ea 如何变化？它就一定是带隙吗？','构造的单一激活式，固定 ρ₀，纵轴 ln(ρ/ρ₀)；不是实测材料拟合。',v=>result(
    [curve('ln(ρ/ρ₀)',points(1/500,1/100,x=>v.Ea/kB*x))],'1/T / K⁻¹','ln(ρ/ρ₀)',`直线斜率 Ea/kB=${f(v.Ea/kB,2)} K；Ea=${f(v.Ea)} eV。带隙还需额外假设。`,rows(['Ea',f(v.Ea),'eV'],['斜率',f(v.Ea/kB,2),'K'],['T=300 K 时 ln(ρ/ρ₀)',f(v.Ea/(300*kB)),'无量纲'])));
  add('24-projects','尺寸趋势也需要固定物理参数',[knob('r','固定跃迁比 r',.2,.9,.05,.6),knob('N','胞数 N',4,24,1,12)],'在 ln|E| 对 N 图中，改变 r 会怎样改变斜率？','SSH 端态重叠包络估计 |E|/A≈rᴺ，A 未定；不是精确有限链能谱。实际数据见参数探索教程。',v=>result(
    [curve('ln(|E|/A)≈N ln r',points(4,24,N=>N*Math.log(v.r),21))],'胞数 N','ln(|E|/A)',`斜率 ln r=${f(Math.log(v.r))}；ξ=1/ln(1/r)=${f(1/Math.log(1/v.r))} 胞。`,rows(['rᴺ',f(v.r**v.N),'归一化重叠估计'],['ξ',f(1/Math.log(1/v.r)),'胞'],['斜率',f(Math.log(v.r)),'每胞']),[[v.N,v.N*Math.log(v.r)]]));
  add('25-ising-transfer','关联很长，仍会最终衰减',[knob('T','温度 kBT/J',.2,4,.1,1)],'低温时，在短链上看不出衰减就能证明长程序吗？','零场、无限、一维最近邻铁磁 Ising，J=1；有限环有额外修正。',v=>{const q=Math.tanh(1/v.T),xi=-1/Math.log(q);return result(
    [curve('⟨s₀sr⟩',points(0,30,r=>q**r,31))],'距离 r / 格点','关联',`q=${f(q)}；ξ=${f(xi)} 格点。任意 T>0 时 ξ 有限。`,rows(['T/J',f(v.T),'kB=1'],['q',f(q),'tanh(J/T)'],['ξ',f(xi),'格点']));});
  add('26-transverse-ising','体准粒子能隙有自己的定义',[knob('g','横场比 g=h/J',0,2,.05,.5)],'g<1 时，这个体色散最小值能否直接叫有限环最低双态劈裂？','无限链 Pauli 规范，J=1，εk=2√(1+g²−2gcos k)；不计算有限环宇称双态。',v=>result(
    [curve('体 εk',points(0,pi,k=>2*Math.sqrt(Math.max(0,1+v.g*v.g-2*v.g*Math.cos(k)))))],'k','εk/J',`体准粒子隙=${f(2*Math.abs(1-v.g))} J；g=1 闭隙。有限 E₁−E₀ 需另读 ED。`,rows(['g',f(v.g),'h/J'],['体隙',f(2*Math.abs(1-v.g)),'J'],['算符','Pauli σ','勿混入 S=σ/2 系数'])));
  add('27-spin-chains','两自旋：产品态和本征态不同',[knob('J','Heisenberg J',.2,2,.1,1)],'反平行产品态与纠缠单重态的能量为什么不同？','单条 Heisenberg 键 H=J S₁·S₂，S=σ/2，ℏ=1；不是经典 Ising 键。',v=>result(
    [curve('单重态',points(.2,2,J=>-.75*J)),curve('三重态',points(.2,2,J=>.25*J)),curve('↑↓ 期望',points(.2,2,J=>-.25*J))],'J','能量',`Es=${f(-.75*v.J)}；Et=${f(.25*v.J)}；↑↓ 期望=${f(-.25*v.J)}；单重—三重间隙=${f(v.J)}。`,rows(['单重态',f(-.75*v.J),'本征能'],['三重态',f(.25*v.J),'三重简并'],['↑↓',f(-.25*v.J),'非本征态期望']),[[v.J,-.75*v.J],[v.J,.25*v.J]]));
  add('28-ssh-boundaries','旋转简并基底，投影密度不变',[knob('theta','基底混合角 / 度',0,90,5,0)],'把左、右端基底旋转以后，两个态的总密度会变吗？','理想正交左右端态的二维子空间示意；画两态平均密度，总和则再乘 2，不是实际有限链波函数。',v=>{const c=Math.cos(v.theta*pi/180)**2,s=1-c;return result(
    [curve('态 φ₁',[[0,c],[1,s]]),curve('态 φ₂',[[0,s],[1,c]]),curve('两态平均',[[0,.5],[1,.5]])],'空间端点','概率',`当前混合角 θ=${f(v.theta)}°；单态权重随角度变化，平均密度始终为左端 0.5、右端 0.5。`,rows(['φ₁ 左端',f(c),'cos²θ'],['φ₂ 左端',f(s),'sin²θ'],['平均左端','0.5','子空间不变量']),[],{bars:true,xticks:[[0,'左端'],[1,'右端']]} );});
  add('29-kitaev-chain','BdG 的正负分支与物理激发',[knob('mu','化学势 μ/t',-3,3,.1,0),knob('delta','配对 Δ/t',.1,1,.1,.7)],'正负分支间距是 2E，为什么独立正准粒子能量仍是 E？','无限 Kitaev 链，t=1，非零实配对；Nambu ±E 表示冗余，开放端态需另算。',v=>{const E=k=>Math.hypot(v.mu+2*Math.cos(k),2*v.delta*Math.sin(k));return result(
    [curve('+E BdG',points(0,pi,E)),curve('−E BdG',points(0,pi,k=>-E(k)))],'k','BdG E/t',`体正准粒子最小能量=${f(kitaevGap(v.mu,v.delta))} t；相界 μ/t=±2。± 分支不代表双倍独立电子态。`,rows(['μ/t',f(v.mu),'化学势'],['Δ/t',f(v.delta),'配对'],['最小正 E/t',f(kitaevGap(v.mu,v.delta)),'体准粒子能标']));});
  add('30-hubbard-chain','U=0 的有限环也有壳层间隔',[knob('L','周期环格点 L',4,24,2,6)],'L=4 与 L=6 的自由半填充电荷代价相同吗？','无相互作用 t=1，自旋简并、半填充 N=L；按单粒子能级排序，不是相互作用 Mott 隙计算。',v=>{const levels=Array.from({length:v.L},(_,j)=>-2*Math.cos(2*pi*j/v.L)).flatMap(e=>[e,e]).sort((a,b)=>a-b),gap=Math.max(0,levels[v.L]-levels[v.L-1]);return result(
    [curve('占据能级',levels.slice(0,v.L).map((e,i)=>[i,e])),curve('未占据能级',levels.slice(v.L).map((e,i)=>[i+v.L,e]))],'自旋分辨态序号','ε/t',`L=${v.L}、N=${v.L}；自由有限电荷代价=${f(gap)} t。尺寸与壳层不同可造成振荡。`,rows(['最高占据',f(levels[v.L-1]),'t'],['最低空态',f(levels[v.L]),'t'],['Δc(L,U=0)',f(gap),'t']),[],{bars:true});});
  add('31-square-lattice','鞍点的两个正交方向',[knob('tp','次近邻跃迁 t′/t',-.4,.4,.05,0)],'同一点沿 x、y 切开，曲线能同时是极小吗？','方格色散，t=1；穿过 (π,0) 的精确正交切线。|t′|<0.5 保持这里两方向曲率异号。',v=>{const E=(x,y)=>-2*(Math.cos(x)+Math.cos(y))-4*v.tp*Math.cos(x)*Math.cos(y);return result(
    [curve('沿 qx：E(π+q,0)',points(-.6,.6,q=>E(pi+q,0))),curve('沿 qy：E(π,q)',points(-.6,.6,q=>E(pi,q)))],'偏移 q（a=1）','E/t',`鞍点 E/t=4t′/t=${f(4*v.tp)}；qx² 系数=${f(-1-2*v.tp)}，qy² 系数=${f(1-2*v.tp)}。`,rows(['鞍点能量',f(4*v.tp),'t'],['qx² 系数',f(-1-2*v.tp),'t'],['qy² 系数',f(1-2*v.tp),'t']));});
  add('32-honeycomb-graphene','键长、Dirac 斜率与质量隙',[knob('m','质量 M/t',0,.8,.05,0),knob('a','键长 aCC（长度单位）',.5,2,.1,1)],'质量使锥变平的同时，两带之间最小间隔是多少？','等强蜂窝的谷附近连续近似，t=ℏ=1；ε±≈±√[M²+(3taCCq/2)²]，不是整条布里渊区能带。',v=>{const E=q=>Math.hypot(v.m,1.5*v.a*q);return result(
    [curve('E+',points(-.4,.4,E)),curve('E−',points(-.4,.4,q=>-E(q)))],'谷附近 q / 长度⁻¹','E/t',`两带隙=${f(2*v.m)} t；ℏvF=${f(1.5*v.a)} t·长度；布拉菲长度=${f(Math.sqrt(3)*v.a)}。`,rows(['aCC',f(v.a),'最近邻键长'],['aBravais',f(Math.sqrt(3)*v.a),'√3aCC'],['谷点带隙',f(2*v.m),'t']));});
  add('33-ising-monte-carlo','接受上坡，不是接受所有上坡',[knob('cost','翻转代价 ΔE/J',-8,8,1,8),knob('T','温度 kBT/J',.5,5,.1,2.3)],'温度升高，同一正能量代价的接受概率会变大吗？','单步 Metropolis 概率示意，J=1；不执行 Markov 链，不证明已热化或样本独立。',v=>{const P=e=>Math.min(1,Math.exp(-e/v.T));return result(
    [curve('接受概率',points(-8,8,P))],'ΔE/J','Pacc',`当前 Pacc=${f(P(v.cost))}；ΔE≤0 时为 1，ΔE>0 时为 exp(−ΔE/kBT)。`,rows(['ΔE/J',f(v.cost),'局部能差'],['kBT/J',f(v.T),'热能'],['接受概率',f(P(v.cost)),'0 到 1']),[[v.cost,P(v.cost)]]);});
  add('34-xy-bkt','单涡旋能量的对数尺度',[knob('rho','固定刚度 ρs',.2,2,.1,1),knob('L','尺度比 L/a',8,256,8,32)],'L 加倍后能量增加量会依赖原来的 L 吗？','连续体指定单位涡旋，E−Ecore=πρs ln(L/a)，核心与边界修正略去；不是平衡温扫，也不测 TBKT。',v=>result(
    [curve('E−Ecore',points(Math.log(4),Math.log(256),x=>pi*v.rho*x))],'ln(L/a)','能量',`斜率 πρs=${f(pi*v.rho)}；尺度加倍增能 πρs ln2=${f(pi*v.rho*Math.log(2))}。`,rows(['L/a',String(v.L),'尺度比'],['E−Ecore',f(pi*v.rho*Math.log(v.L)),'能量'],['E(2L)−E(L)',f(pi*v.rho*Math.log(2)),'相同刚度下']),[[Math.log(v.L),pi*v.rho*Math.log(v.L)]]));
  add('35-chern-models','有隙相区之间必须检查闭隙点',[knob('m','QWZ 质量 m/t',-3,3,.1,0)],'闭隙行能否为了画连续曲线而强行填上 C=0？','QWZ t=1，A=i⟨u|∂u⟩；图是已知解析相区，不是新的离散 FHS 数值积分。',v=>{const C=qwzC(v.m);return result(
    [curve('下带 C',[[ -3,0],[-2.001,0],[-2,null],[-1.999,1],[-.001,1],[0,null],[.001,-1],[1.999,-1],[2,null],[2.001,0],[3,0]])],'m/t','下带 C',`解析体隙=${f(qwzGap(v.m))} t；${C===null?'能隙闭合：有隙单带 C 未定义':`有隙下带 C=${C}`}。`,rows(['m/t',f(v.m),'质量'],['体隙/t',f(qwzGap(v.m)),'2min|m−mc|'],['下带 C',C===null?'未定义':String(C),'固定本教程约定']),C===null?[]:[[v.m,C]],{vlines:[-2,0,2]});});
  const api={registry,defaults:topic=>Object.fromEntries(registry[topic].controls.map(c=>[c.key,c.value])),evaluate:(topic,values)=>registry[topic].calculate(values),format:f,qwzC,qwzGap,kitaevGap};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else scope.TeachingModels=api;
})(typeof window!=='undefined'?window:globalThis);
