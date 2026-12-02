/* Run after starting the local server with npm run serve. */
const {chromium} = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const assert = require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const simulationCatalog=JSON.parse(fs.readFileSync(path.join(root,'simulations/catalog.json'),'utf8'));
const base=process.env.BASE_URL || 'http://127.0.0.1:8000';
const output=path.join(root,'test-results');
fs.mkdirSync(output,{recursive:true});
async function run(){
  const edgeInstalled=process.platform==='win32' && ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Microsoft/Edge/Application/msedge.exe'].some(p=>fs.existsSync(p));
  const channel=process.env.BROWSER_CHANNEL || (edgeInstalled?'msedge':undefined);
  const browser=await chromium.launch({headless:true,...(channel?{channel}:{})});
  const context=await browser.newContext({viewport:{width:1440,height:1000},deviceScaleFactor:1,colorScheme:'light'});
  const page=await context.newPage();
  const failures=[];
  page.on('pageerror',e=>failures.push(e.message));
  page.on('console',m=>{if(m.type()==='error')failures.push(m.text());});
  page.on('response',r=>{if(r.status()>=400)failures.push(r.status()+' '+r.url());});
  async function noOverflow(){assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Document overflows viewport at '+page.url());}
  try {
    const files=[...fs.readdirSync(root).filter(f=>f.endsWith('.html')),...fs.readdirSync(path.join(root,'chapters')).filter(f=>f.endsWith('.html')).map(f=>'chapters/'+f)];
    for(const file of files){const response=await page.goto(base+'/'+file);assert.equal(response.status(),200);assert.equal(await page.locator('h1').count(),1);await noOverflow();}
    console.log(`PASS: ${files.length} pages load, one primary heading each, no desktop overflow.`);
    await page.goto(base+'/index.html');
    await page.evaluate(()=>document.fonts.ready);
    await page.screenshot({path:path.join(output,'home-desktop.png')});
    await page.locator('#search-open').click();
    await page.locator('#search-input').fill('Hubbard');
    assert.ok(await page.locator('.search-result').count()>=2);
    await page.keyboard.press('Escape');
    await page.keyboard.press('Control+k');
    await page.locator('#search-input').fill('不存在的XYZ词条');
    assert.match(await page.locator('#search-results').innerText(),/没有找到/);
    await page.keyboard.press('Escape');
    await page.locator('#search-dialog').waitFor({state:'hidden'});
    await page.locator('#theme-toggle').click();
    assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
    await page.reload();
    assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
    await page.screenshot({path:path.join(output,'home-dark.png')});
    await page.locator('#theme-toggle').click();
    console.log('PASS: full-text search, empty results, keyboard shortcut and persistent theme.');
    await page.goto(base+'/chapters/10-tight-binding.html');
    assert.ok(await page.locator('math').count()>=3);
    await page.locator('.quick-quiz input[value="0"]').check();
    await page.locator('.quick-quiz button').click();
    assert.match(await page.locator('.quiz-result').innerText(),/再想/);
    await page.locator('.quick-quiz input[value="2"]').check();
    await page.locator('.quick-quiz button').click();
    assert.match(await page.locator('.quiz-result').innerText(),/答对/);
    await page.locator('#reset-progress').click();
    await page.locator('.mark-complete').click();
    assert.equal(await page.locator('#progress-label').innerText(),'1 / 36');
    await page.reload();
    assert.equal(await page.locator('.mark-complete').getAttribute('aria-pressed'),'true');
    await page.locator('.exercise details.answer').first().locator('summary').click();
    assert.equal(await page.locator('.exercise details.answer').first().getAttribute('open'),'');
    await page.evaluate(()=>window.scrollTo(0,0));
    await page.screenshot({path:path.join(output,'chapter-desktop.png')});
    await page.goto(base+'/index.html');
    assert.match(await page.locator('#continue-reading').getAttribute('href'),/10-tight-binding/);
    await page.goto(base+'/reference.html');
    await page.locator('#glossary-filter').fill('effective mass');
    assert.equal(await page.locator('.glossary-item:visible').count(),1);
    console.log('PASS: rendered mathematics, exercise disclosure, quiz feedback, persistent progress and glossary filter.');
    await page.goto(base+'/labs.html#ssh');
    await page.waitForFunction(()=>{const top=document.getElementById('ssh').getBoundingClientRect().top;return top>=60&&top<=140;},{},{timeout:5000});
    await page.screenshot({path:path.join(output,'ssh-viewport.png')});
    assert.equal(await page.locator('[data-lab]').count(),6);
    for(const panel of await page.locator('[data-lab]').all()){
      assert.ok(await panel.locator('.lab-plot .plot-curve').count()>0);
      const first=panel.locator('input[type=range]').first();
      const before=await panel.locator('.lab-readout').innerText();
      await first.focus();await first.press('End');
      assert.notEqual(await panel.locator('.lab-readout').innerText(),before);
      assert.ok(!/NaN|Infinity/.test(await panel.locator('.plot-wrap').innerHTML()));
      await panel.locator('.lab-reset').click();
    }
    await page.locator('#ssh-t1').evaluate(el=>{el.value='1';el.dispatchEvent(new Event('input',{bubbles:true}));});
    assert.match(await page.locator('#ssh .lab-readout').innerText(),/能隙闭合/);
    await page.screenshot({path:path.join(output,'labs-desktop.png'),fullPage:true});
    console.log('PASS: six SVG experiments update and reset; SSH closing point reports undefined winding.');
    await page.goto(base+'/models.html');
    assert.equal(await page.locator('.model-gallery-card').count(),simulationCatalog.cases.length);
    assert.equal(await page.locator('.model-topic-list li').count(),11);
    await page.screenshot({path:path.join(output,'models-gallery-desktop.png')});
    for(const file of files.filter(f=>f.startsWith('chapters/'))){
      await page.goto(base+'/'+file);
      for(const img of await page.locator('.simulation-figure img').all()){
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(el=>el.decode());
        assert.ok(await img.evaluate(el=>el.complete&&el.naturalWidth>500));
        assert.ok((await img.getAttribute('alt')).length>8);
      }
      await noOverflow();
    }
    await page.goto(base+'/chapters/28-ssh-boundaries.html#simulation-ssh_open');
    await page.locator('.simulation-figure').scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(output,'ssh-numerical-chapter.png')});
    const raw=await page.request.get(base+'/simulations/validation.json');
    assert.equal((await raw.json()).passed,true);
    console.log('PASS: 11 model topics, '+simulationCatalog.cases.length+' numerical cases and all chapter figures, captions and reproducibility links.');
    await page.goto(base+'/book.html');
    await page.evaluate(()=>window.dispatchEvent(new Event('beforeprint')));
    assert.equal(await page.locator('details:not([open])').count(),0);
    await page.emulateMedia({media:'print'});
    assert.equal(await page.locator('.topbar').isVisible(),false);
    await page.emulateMedia({media:'screen'});
    await page.evaluate(()=>window.dispatchEvent(new Event('afterprint')));
    console.log('PASS: complete-book print layout expands all solutions and hides navigation.');
    await page.setViewportSize({width:390,height:844});
    for(const file of ['index.html','roadmap.html','reference.html','resources.html','models.html','labs.html','chapters/18-response.html','chapters/33-ising-monte-carlo.html','chapters/35-chern-models.html']){await page.goto(base+'/'+file);await noOverflow();}
    await page.goto(base+'/index.html');
    await page.screenshot({path:path.join(output,'home-mobile.png'),fullPage:true});
    await page.locator('#menu-toggle').click();
    assert.equal(await page.locator('#menu-toggle').getAttribute('aria-expanded'),'true');
    assert.equal(await page.locator('#sidebar').evaluate(el=>el.inert),false);
    await page.keyboard.press('Escape');
    assert.equal(await page.locator('#sidebar').evaluate(el=>el.inert),true);
    console.log('PASS: mobile layouts fit viewport and navigation opens/closes with keyboard support.');
    assert.deepEqual(failures,[],'Browser errors');
    const offline=await browser.newContext({offline:true,viewport:{width:1280,height:900}});
    const local=await offline.newPage();
    const localErrors=[];local.on('pageerror',e=>localErrors.push(e.message));
    await local.goto(pathToFileURL(path.join(root,'index.html')).href);
    assert.ok(await local.locator('h1').isVisible());
    await local.locator('#search-open').click();await local.locator('#search-input').fill('声子');
    assert.ok(await local.locator('.search-result').count()>0);
    await local.goto(pathToFileURL(path.join(root,'chapters/10-tight-binding.html')).href);
    assert.ok(await local.locator('math').count()>0);
    await local.goto(pathToFileURL(path.join(root,'labs.html')).href);
    assert.equal(await local.locator('.lab-plot').count(),6);
    assert.equal(await local.locator('.lab-readout:empty').count(),0);
    await local.goto(pathToFileURL(path.join(root,'chapters/33-ising-monte-carlo.html')).href);
    for(const img of await local.locator('.simulation-figure img').all()){await img.scrollIntoViewIfNeeded();await img.evaluate(el=>el.decode());assert.ok(await img.evaluate(el=>el.naturalWidth>500));}
    assert.deepEqual(localErrors,[]);
    await offline.close();
    console.log('PASS: file:// reading, local equations, search and experiments work with browser network offline.');
    console.log('All browser checks passed. Screenshots: test-results/');
  } finally {await browser.close();}
}
run().catch(error=>{console.error(error);process.exitCode=1;});
