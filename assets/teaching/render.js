/* Shared by build-time rendering and the offline browser controller. */
(function(scope){
  'use strict';
  const M=typeof module!=='undefined'&&module.exports?require('./models.js'):scope.TeachingModels;
  const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  function chart(data,title){
    const W=700,H=350,L=78,R=24,T=30,B=65;
    const valid=data.series.flatMap(s=>s.points).concat(data.markers||[]).filter(p=>p[1]!==null&&p.every(Number.isFinite));
    let xmin=Math.min(...valid.map(p=>p[0])),xmax=Math.max(...valid.map(p=>p[0]));
    let ymin=Math.min(...valid.map(p=>p[1])),ymax=Math.max(...valid.map(p=>p[1]));
    if(data.bars){ymin=Math.min(0,ymin);ymax=Math.max(0,ymax);xmin-=.5;xmax+=.5;}
    if(xmin===xmax){xmin-=.5;xmax+=.5;}
    if(ymin===ymax){ymin-=.5;ymax+=.5;}
    const dy=ymax-ymin,nonnegative=ymin>=0;
    ymin=nonnegative?Math.max(0,ymin-dy*.07):ymin-dy*.07;ymax+=dy*.08;
    const X=x=>L+(x-xmin)/(xmax-xmin)*(W-L-R),Y=y=>H-B-(y-ymin)/(ymax-ymin)*(H-T-B);
    let html=`<title>${esc(title)}</title><desc>${esc(data.readout)} 横轴 ${esc(data.xlabel)}；纵轴 ${esc(data.ylabel)}。具体数值另见下方表格。</desc>`;
    const tick=(value,span)=>M.format(value,Math.max(0,Math.min(6,2-Math.floor(Math.log10(Math.abs(span)||1)))));
    const xticks=data.xticks||Array.from({length:5},(_,i)=>[xmin+(xmax-xmin)*i/4,tick(xmin+(xmax-xmin)*i/4,xmax-xmin)]);
    xticks.forEach(([x,label])=>{html+=`<text x="${X(x)}" y="${H-B+26}" class="teaching-axis-label" text-anchor="middle">${esc(label)}</text>`;});
    for(let i=0;i<=4;i++){
      const y=ymin+(ymax-ymin)*i/4;
      html+=`<path d="M${L} ${Y(y)}H${W-R}" class="teaching-grid"/><text x="${L-12}" y="${Y(y)+5}" text-anchor="end" class="teaching-axis-label">${esc(tick(y,ymax-ymin))}</text>`;
    }
    html+=`<path d="M${L} ${T}V${H-B}H${W-R}" class="teaching-axis"/><text x="${L}" y="19" class="teaching-axis-label">${esc(data.ylabel)}</text><text x="${W-R}" y="${H-12}" text-anchor="end" class="teaching-axis-label">${esc(data.xlabel)}</text>`;
    (data.vlines||[]).forEach(x=>{html+=`<path d="M${X(x)} ${T}V${H-B}" class="teaching-boundary"/>`;});
    data.series.forEach((series,i)=>{
      if(data.bars){
        const n=series.points.length,width=Math.min(42,(W-L-R)/(Math.max(2,n)*1.4))/data.series.length;
        series.points.forEach(([x,y])=>{if(y===null)return;const dx=(i-(data.series.length-1)/2)*width;html+=`<rect x="${X(x)+dx-width*.42}" y="${Math.min(Y(y),Y(0))}" width="${width*.84}" height="${Math.abs(Y(y)-Y(0))}" class="teaching-bar teaching-series-${i}"/>`;});
      }else{
        let pen=false,path='';
        series.points.forEach(([x,y])=>{if(y===null){pen=false;return;}path+=(pen?'L':'M')+X(x).toFixed(3)+' '+Y(y).toFixed(3)+' ';pen=true;});
        html+=`<path d="${path}" class="teaching-line teaching-series-${i}"/>`;
      }
    });
    (data.markers||[]).forEach(([x,y])=>{html+=`<circle cx="${X(x)}" cy="${Y(y)}" r="5" class="teaching-marker"/>`;});
    return html;
  }
  function legend(data){return data.series.map((s,i)=>`<li><span class="teaching-swatch teaching-series-${i}" aria-hidden="true"></span>${esc(s.label)}</li>`).join('');}
  function table(data){return data.rows.map(row=>'<tr>'+row.map((value,i)=>`<${i===0?'th scope="row"':'td'}>${esc(value)}</${i===0?'th':'td'}>`).join('')+'</tr>').join('');}
  function widget(topic,id){
    const spec=M.registry[topic];if(!spec)throw Error('Unknown teaching topic '+topic);
    const value=M.defaults(topic),data=M.evaluate(topic,value);
    const inputs=spec.controls.map(c=>`<label for="${id}-${c.key}"><span>${esc(c.label)} <output for="${id}-${c.key}">${esc(M.format(c.value))}</output></span><input id="${id}-${c.key}" data-teaching-param="${c.key}" type="range" min="${c.min}" max="${c.max}" step="${c.step}" value="${c.value}" disabled></label>`).join('');
    const guide=data.bars?'同组柱从左到右对应图例顺序；下方表格另列关键数值。':'标记圆点表示当前参数对应的值（如有）；实线、虚线与点线分别对应图例。';
    return `<section class="teaching-widget" data-teaching="${topic}" id="${id}"><h3>${esc(spec.title)}</h3><p class="teaching-prompt"><strong>先预测：</strong>${esc(spec.predict)}</p><div class="teaching-controls">${inputs}<button type="button" class="text-button teaching-reset" disabled>恢复初值</button></div><figure class="teaching-figure"><svg class="teaching-chart" viewBox="0 0 700 350" role="img" aria-label="${esc(spec.title)}">${chart(data,spec.title)}</svg><figcaption><ul class="teaching-legend">${legend(data)}</ul><p>${guide}</p></figcaption></figure><p class="teaching-readout" aria-live="polite">${esc(data.readout)}</p><div class="table-scroll"><table class="teaching-data"><caption>当前参数的计算读数</caption><thead><tr><th scope="col">量</th><th scope="col">数值</th><th scope="col">单位或含义</th></tr></thead><tbody>${table(data)}</tbody></table></div><div class="teaching-reflection"><label for="${id}-prediction">我的预测与观察<input id="${id}-prediction" type="text" maxlength="240" placeholder="先写预测，调参后再核对" disabled></label><button type="button" class="button small teaching-compare" disabled>对照我的预测</button><p class="teaching-feedback" aria-live="polite"></p></div><p class="model-note"><strong>模型与限制：</strong>${esc(spec.note)}</p></section>`;
  }
  const api={chart,legend,table,widget};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else scope.TeachingRender=api;
})(typeof window!=='undefined'?window:globalThis);
