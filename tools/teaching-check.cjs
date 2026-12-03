/* Check important physical identities and all controls of chapter explainers. */
const assert=require('node:assert/strict');
const fs=require('node:fs');
const M=require('../assets/teaching/models.js');
const R=require('../assets/teaching/render.js');
const near=(a,b,tol=1e-9)=>assert.ok(Math.abs(a-b)<tol,`${a} != ${b}`);
const evaluate=(topic,override={})=>M.evaluate(topic,{...M.defaults(topic),...override});
const at=(result,x,series=0)=>result.series[series].points.find(([xx])=>Math.abs(xx-x)<1e-8)?.[1];
assert.equal(Object.keys(M.registry).length,36);
let configurations=0;
for(const [topic,spec] of Object.entries(M.registry)){
  const html=fs.readFileSync(require('node:path').join(__dirname,'..','chapters',topic+'.html'),'utf8');
  assert.ok(html.includes(`data-teaching="${topic}"`),topic);
  const settings=[M.defaults(topic)];
  for(const control of spec.controls)for(const value of [control.min,control.max])settings.push({...M.defaults(topic),[control.key]:value});
  for(const values of settings){
    const data=M.evaluate(topic,values);configurations++;
    assert.ok(data.rows.length&&data.readout.length>10,topic);
    for(const series of data.series)for(const [x,y] of series.points)assert.ok(Number.isFinite(x)&&(y===null||Number.isFinite(y)),topic);
    const svg=R.chart(data,spec.title);
    assert.ok(!/NaN|Infinity|undefined/.test(svg),topic);
    assert.ok(svg.includes('<desc>')&&svg.includes('<title>'),topic);
  }
}
near(at(evaluate('02-quantum',{v:.003}),0)*2,.006);
near(at(evaluate('09-bloch',{v:.02}),0)*2,.04);
const tight=evaluate('10-tight-binding',{t:.5,e:1}).series[0].points.map(p=>p[1]);near(Math.max(...tight)-Math.min(...tight),2);
near(at(evaluate('05-reciprocal'),0),1);
near(Number(evaluate('03-statistics').rows[0][1]),1/(Math.E+1),1e-5);
near(Number(evaluate('08-fermi-gas',{n:8}).rows[1][1]),4);
for(const ratio of [.1,1,8]){const r=evaluate('11-semiconductors',{n:ratio});near(Number(r.rows[0][1])*Number(r.rows[1][1]),1,1e-4);}
const ipr=evaluate('19-disorder',{M:20});near(ipr.series[0].points.reduce((s,p)=>s+p[1],0),1);near(ipr.series[0].points.reduce((s,p)=>s+p[1]**2,0),.05);
for(const theta of [0,30,45,90]){const r=evaluate('28-ssh-boundaries',{theta});near(at(r,0,0)+at(r,0,1),1);near(at(r,0,2),.5);near(at(r,1,2),.5);}
near(Number(evaluate('30-hubbard-chain',{L:6}).rows[2][1]),2);near(Number(evaluate('30-hubbard-chain',{L:4}).rows[2][1]),0);
near(M.kitaevGap(2,.7),0);near(M.kitaevGap(-2,.7),0);near(M.kitaevGap(0,.7),1.4);
assert.equal(M.qwzC(-3),0);assert.equal(M.qwzC(-1),1);assert.equal(M.qwzC(1),-1);assert.equal(M.qwzC(3),0);assert.equal(M.qwzC(0),null);
for(const mass of [-2,0,2])near(M.qwzGap(mass),0);
for(const cost of [-8,0,8]){const r=evaluate('33-ising-monte-carlo',{cost});const p=r.markers[0][1];assert.ok(p>=0&&p<=1);if(cost<=0)near(p,1);}
console.log(`PASS: 36 chapter explainers, ${configurations} control configurations; band gaps, normalization, degeneracy, shell effects and topology checks.`);
