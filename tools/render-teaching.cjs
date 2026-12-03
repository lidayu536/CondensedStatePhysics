/* Materialize default plots and data, so explanations also work without JS. */
const fs=require('node:fs');
const path=require('node:path');
const R=require('../assets/teaching/render.js');
const root=path.resolve(__dirname,'..');
const files=[...fs.readdirSync(root).filter(n=>n.endsWith('.html')).map(n=>path.join(root,n)),...fs.readdirSync(path.join(root,'chapters')).filter(n=>n.endsWith('.html')).map(n=>path.join(root,'chapters',n))];
let count=0;
for(const file of files){
  const source=fs.readFileSync(file,'utf8');
  const rendered=source.replace(/<!--teaching:([a-z0-9-]+):([a-z0-9-]+)-->/g,(_,topic,id)=>{count++;return R.widget(topic,id);});
  if(rendered!==source)fs.writeFileSync(file,rendered);
}
if(count!==72)throw Error('Expected 36 chapter and 36 book teaching widgets, got '+count);
console.log('Rendered '+count+' default SVG teaching plots, controls and numerical tables offline.');
