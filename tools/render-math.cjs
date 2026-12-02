const fs = require('node:fs');
const path = require('node:path');
const katex = require('katex');
const root = path.resolve(__dirname, '..');
const dest = path.join(root, 'assets/vendor/katex');
fs.mkdirSync(dest, {recursive:true});
const dist = path.join(root, 'node_modules/katex/dist');
fs.copyFileSync(path.join(dist, 'katex.min.css'), path.join(dest, 'katex.min.css'));
fs.cpSync(path.join(dist, 'fonts'), path.join(dest, 'fonts'), {recursive:true});
fs.copyFileSync(path.join(root, 'node_modules/katex/LICENSE'), path.join(dest, 'LICENSE'));
const files = [...fs.readdirSync(root).filter(n=>n.endsWith('.html')).map(n=>path.join(root,n)), ...fs.readdirSync(path.join(root,'chapters')).filter(n=>n.endsWith('.html')).map(n=>path.join(root,'chapters',n))];
let count=0;
for (const file of files) {
  let source = fs.readFileSync(file,'utf8');
  source = source.replace(/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g, (_, block, inline) => {
    count++;
    const formula=block ?? inline;
    return katex.renderToString(formula, {displayMode:block!==undefined,throwOnError:true,strict:'error',output:'htmlAndMathml',trust:false});
  });
  fs.writeFileSync(file,source);
}
console.log(`Rendered ${count} formulas offline using KaTeX ${katex.version}.`);
