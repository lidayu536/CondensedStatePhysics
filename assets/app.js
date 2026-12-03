(function () {
  'use strict';
  const $ = (s, parent=document) => parent.querySelector(s);
  const $$ = (s, parent=document) => [...parent.querySelectorAll(s)];
  const root=document.body.dataset.root || '';
  const memory={};
  let persistent=true;
  const storage={get(key, fallback){try {return JSON.parse(localStorage.getItem('csp-v1-'+key)) ?? fallback;} catch {persistent=false;return memory[key] ?? fallback;}},set(key,value){memory[key]=value;try {localStorage.setItem('csp-v1-'+key,JSON.stringify(value));} catch {persistent=false;}}};
  const chapters=(window.COURSE_SEARCH||[]).filter(c=>c.url.startsWith('chapters/'));
  const slugs=new Set(chapters.map(c=>c.url.split('/')[1].replace('.html','')));
  const stored=storage.get('completed',[]);
  let completed=new Set(Array.isArray(stored)?stored.filter(s=>slugs.has(s)):[]);
  const page=document.body.dataset.page;
  if (slugs.has(page)) storage.set('last',page);
  const last=storage.get('last',null);
  const start=$('#continue-reading');
  if(start && slugs.has(last)){start.href=root+'chapters/'+last+'.html';start.textContent='继续上次阅读';}
  function paintProgress(){
    $$('[data-progress]').forEach(el=>el.classList.toggle('is-complete',completed.has(el.dataset.progress)));
    $('#progress-label').textContent=completed.size+' / '+chapters.length;
    $('#course-progress').value=completed.size;
    $$('.mark-complete').forEach(button=>{const done=completed.has(button.dataset.slug);button.setAttribute('aria-pressed',String(done));button.textContent=done?'已学完 · 点击撤销':'标记已学';});
  }
  $$('.mark-complete').forEach(button=>button.addEventListener('click',()=>{const s=button.dataset.slug;completed.has(s)?completed.delete(s):completed.add(s);storage.set('completed',[...completed]);paintProgress();}));
  $('#reset-progress').addEventListener('click',()=>{completed.clear();storage.set('completed',[]);paintProgress();$('#reset-progress').textContent='已重置学习记录';});
  paintProgress();
  if(!persistent) $$('.lesson-completion .muted').forEach(el=>el.textContent='当前浏览器限制存储，进度仅在本页暂存');
  const theme=storage.get('theme',null);
  if(theme==='dark' || (!theme && window.matchMedia('(prefers-color-scheme: dark)').matches)) document.documentElement.dataset.theme='dark';
  function themeLabel(){const dark=document.documentElement.dataset.theme==='dark';const label=dark?'切换浅色模式':'切换深色模式';$('#theme-toggle').setAttribute('aria-label',label);$('#theme-toggle').title=label;}
  themeLabel();
  $('#theme-toggle').addEventListener('click',()=>{const next=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=next;storage.set('theme',next);themeLabel();});
  const mobile=window.matchMedia('(max-width: 760px)');
  function toggleSidebar(open){document.body.classList.toggle('sidebar-open',open);$('#menu-toggle').setAttribute('aria-expanded',String(open));$('#menu-toggle').setAttribute('aria-label',open?'关闭课程目录':'打开课程目录');$('#sidebar').inert=mobile.matches&&!open;}
  toggleSidebar(false);
  $('#menu-toggle').addEventListener('click',()=>toggleSidebar(!document.body.classList.contains('sidebar-open')));
  $('#sidebar-shade').addEventListener('click',()=>toggleSidebar(false));
  mobile.addEventListener('change',()=>toggleSidebar(false));
  const dialog=$('#search-dialog'),search=$('#search-input'),results=$('#search-results');
  function openSearch(){toggleSidebar(false);if(!dialog.open)dialog.showModal();search.focus();search.select();renderSearch();}
  function safeElement(tag,text,cls){const node=document.createElement(tag);node.textContent=text;if(cls)node.className=cls;return node;}
  function renderSearch(){
    const query=search.value.trim().toLocaleLowerCase();
    const tokens=query.split(/\s+/).filter(Boolean);
    let found=(window.COURSE_SEARCH||[]).map(c=>({c,score:tokens.reduce((score,t)=>score+(c.title.toLocaleLowerCase().includes(t)?12:0)+(c.excerpt.toLocaleLowerCase().includes(t)?4:0)+(c.text.toLocaleLowerCase().includes(t)?1:0),0)})).filter(({c})=>!query||tokens.every(t=>(c.title+' '+c.excerpt+' '+c.text).toLocaleLowerCase().includes(t))).sort((a,b)=>b.score-a.score).slice(0,query?16:6);
    results.replaceChildren();
    if(!found.length){results.append(safeElement('p','没有找到匹配内容。试试缩短关键词，或使用中文术语。','muted'));return;}
    if(!query) results.append(safeElement('p','从基础章节开始，或输入关键词。','search-hint'));
    found.forEach(({c})=>{const a=document.createElement('a');a.className='search-result';a.href=root+c.url;a.append(safeElement('strong',(c.number?'第 '+c.number+' 章 · ':'')+c.title));a.append(safeElement('p',c.excerpt));results.append(a);});
  }
  $('#search-open').addEventListener('click',openSearch);
  $('#search-close').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',event=>{if(event.target===dialog){const r=dialog.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)dialog.close();}});
  search.addEventListener('input',renderSearch);
  document.addEventListener('keydown',event=>{if((event.ctrlKey||event.metaKey)&&event.key.toLowerCase()==='k'){event.preventDefault();openSearch();}if(event.key==='Escape'){if(dialog.open){event.preventDefault();dialog.close();}toggleSidebar(false);}});
  $$('.quick-quiz').forEach(quiz=>{
    const form=$('form',quiz);if(!form)return;
    form.addEventListener('submit',event=>{event.preventDefault();const selected=$('input:checked',form);if(!selected)return;const good=Number(selected.value)===Number(quiz.dataset.answer);const result=$('.quiz-result',quiz);result.className='quiz-result '+(good?'correct':'incorrect');result.textContent=(good?'答对了。':'再想一想。')+quiz.dataset.explanation+' 下面已展开完整推导与各选项解释。';$('.quiz-solution',quiz).open=true;});
    $('.quiz-retry',quiz).addEventListener('click',()=>{form.reset();$('.quiz-result',quiz).textContent='';$('.quiz-solution',quiz).open=false;$('input',form).focus();});
  });
  const filter=$('#glossary-filter');
  if(filter)filter.addEventListener('input',()=>{const q=filter.value.trim().toLocaleLowerCase();let count=0;$$('.glossary-item').forEach(el=>{el.hidden=!el.textContent.toLocaleLowerCase().includes(q);if(!el.hidden)count++;});$('#glossary-count').textContent='找到 '+count+' 个术语';});
  let closedDetails=[];
  window.addEventListener('beforeprint',()=>{closedDetails=$$('details:not([open])');closedDetails.forEach(el=>el.open=true);});
  window.addEventListener('afterprint',()=>{closedDetails.forEach(el=>el.open=false);closedDetails=[];});
  $$('.print-page').forEach(button=>button.addEventListener('click',()=>window.print()));

  // SVG plots use a fixed viewBox and numerical model data; no external requests.
  const P=window.PhysicsModels;
  if(!P)return;
  const pi=Math.PI;
  const fmt=(n,d=3)=>Number(n.toFixed(d)).toString();
  function draw(svg,series,range,xlabel,ylabel,markers=[]){
    const [xmin,xmax,ymin,ymax]=range;
    const W=700,H=340,L=62,R=24,T=26,B=52;
    const x=v=>L+(v-xmin)/(xmax-xmin)*(W-L-R);
    const y=v=>H-B-(v-ymin)/(ymax-ymin)*(H-T-B);
    let text='';
    for(let i=0;i<=4;i++){
      const xv=xmin+(xmax-xmin)*i/4,yv=ymin+(ymax-ymin)*i/4;
      text+=`<line x1="${x(xv)}" y1="${T}" x2="${x(xv)}" y2="${H-B}" class="plot-grid"/><text x="${x(xv)}" y="${H-B+24}" class="plot-label" text-anchor="middle">${fmt(xv,2)}</text>`;
      text+=`<line x1="${L}" y1="${y(yv)}" x2="${W-R}" y2="${y(yv)}" class="plot-grid"/><text x="${L-12}" y="${y(yv)+5}" class="plot-label" text-anchor="end">${fmt(yv,2)}</text>`;
    }
    text+=`<path d="M${L} ${T}V${H-B}H${W-R}" class="plot-axis" fill="none"/><text x="${W-R}" y="${H-9}" text-anchor="end" class="plot-label">${xlabel}</text><text x="${L}" y="17" class="plot-label">${ylabel}</text>`;
    series.forEach((points,i)=>{text+=`<path d="${points.map(([a,b],j)=>(j?'L':'M')+x(a).toFixed(3)+' '+y(b).toFixed(3)).join(' ')}" class="plot-curve ${i?'plot-secondary':''}"/>`;});
    markers.forEach(([a,b])=>{text+=`<circle cx="${x(a)}" cy="${y(b)}" r="5" fill="var(--accent)"/>`;});
    svg.innerHTML=text;
  }
  function drawSSH(svg,t1,t2){
    // Equal units on both axes preserve the circular d-vector trajectory.
    const X=v=>120+48*v,Y=v=>150-48*v;
    const points=P.samples(k=>0,-pi,pi,201).map(([k])=>[t1+t2*Math.cos(k),t2*Math.sin(k)]);
    const d=points.map(([x,y],i)=>(i?'L':'M')+X(x).toFixed(2)+' '+Y(y).toFixed(2)).join(' ');
    svg.innerHTML=`<path d="M32 ${Y(0)}H340M${X(0)} 25V255" class="plot-axis"/><path d="${d}Z" class="plot-curve"/><circle cx="${X(0)}" cy="${Y(0)}" r="4" fill="var(--ink)"/><text x="${X(0)-8}" y="${Y(0)+20}" class="plot-label">0</text><text x="330" y="${Y(0)-10}" class="plot-label">dx</text><text x="${X(0)+8}" y="30" class="plot-label">dy</text><text x="180" y="288" text-anchor="middle" class="plot-label">固定晶胞约定的 d 平面轨迹</text>`;
  }
  $$('[data-lab]').forEach(panel=>{
    const inputs=$$('input[type=range]',panel);
    function update(){
      const v={};inputs.forEach(input=>{v[input.dataset.param]=Number(input.value);$('#'+input.id+'-value').value=fmt(Number(input.value),2);});
      const svg=$('.lab-plot',panel),kind=panel.dataset.lab;
      let series,range,xlabel='ka',ylabel='',readout='';
      if(kind==='band'){series=[P.samples(k=>P.band(k,v.t,v.offset),-pi,pi)];range=[-pi,pi,-6.5,6.5];ylabel='E / eV';readout=`带底 ${fmt(v.offset-2*v.t)} eV；带顶 ${fmt(v.offset+2*v.t)} eV；带宽 ${fmt(4*v.t)} eV。改变 ε₀ 只平移，不改带宽。`;}
      if(kind==='phonon'){series=[P.samples(k=>P.phonon(k,v.K,v.M),-pi,pi)];range=[-pi,pi,0,9.2];ylabel='ω（无量纲）';readout=`最大角频率 ${fmt(2*Math.sqrt(v.K/v.M))}；长波斜率的大小 ${fmt(Math.sqrt(v.K/v.M))}。增大质量降低频率，增大弹性提高频率。`;}
      if(kind==='fermi'){series=[P.samples(e=>P.fermi(e,v.T),-.2,.2,801)];range=[-.2,.2,0,1.05];xlabel='ε − μ / eV';ylabel='f';readout=`kBT = ${fmt(P.KB*v.T*1000,2)} meV；在 ε=μ 处显示 f=0.5。温度越低，边界越陡。`;}
      if(kind==='landau'){
        series=[P.samples(m=>P.landau(m,v.a,v.h),-2,2,801)];const ys=series[0].map(p=>p[1]);const low=Math.min(...ys);range=[-2,2,Math.min(-1.5,low-.3),Math.max(2,Math.max(...ys)+.3)];xlabel='m';ylabel='f';
        const candidates=series[0].filter((p,i,a)=>i>0&&i<a.length-1&&p[1]<=a[i-1][1]&&p[1]<=a[i+1][1]&&Math.abs(p[1]-low)<1e-4);
        draw(svg,series,range,xlabel,ylabel,candidates);
        readout=`绘图区内最低自由能约 ${fmt(low)}；对应 m≈${candidates.map(p=>fmt(p[0],2)).join('、')||'区间端点'}。${v.a<0&&v.h===0?'零场双阱对称，两个最低点等价。':'非零外场打破 m 与 −m 的等价；a>0 零场为单阱。'}`;
      }
      if(kind==='ssh'){series=[P.samples(k=>P.ssh(k,v.t1,v.t2),-pi,pi),P.samples(k=>-P.ssh(k,v.t1,v.t2),-pi,pi)];range=[-pi,pi,-4.3,4.3];xlabel='k';ylabel='E';const w=P.winding(v.t1,v.t2);readout=`体能隙 ${fmt(2*Math.abs(v.t1-v.t2))}；${w===null?'能隙闭合，绕数在此临界点未定义。':'按本页约定绕数 '+w+'。'} ${w===1?'闭合轨迹包围原点。':w===0?'闭合轨迹不包围原点。':''}`;drawSSH($('.ssh-loop',panel),v.t1,v.t2);}
      if(kind==='diffraction'){series=[P.samples(q=>P.diffraction(q,v.N),-2*pi,2*pi,2001)];range=[-2*pi,2*pi,0,1.05];xlabel='qa';ylabel='I / N²';readout=`${v.N} 个散射中心；主峰最近零点距中心 Δ(qa)=2π/N≈${fmt(2*pi/v.N)}。峰高归一化为 1，N 越大主峰越窄。`;}
      if(kind!=='landau')draw(svg,series,range,xlabel,ylabel);
      $('.lab-readout',panel).textContent=readout;
    }
    inputs.forEach(input=>input.addEventListener('input',update));
    $('.lab-reset',panel).addEventListener('click',()=>{inputs.forEach(input=>input.value=input.defaultValue);update();});
    update();
  });
})();
