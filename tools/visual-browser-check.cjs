/* Check teaching diagrams in actual layout, including hint toggles and offline figures. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'..');
const base=process.env.BASE_URL||'http://127.0.0.1:8000';
const inventory=JSON.parse(fs.readFileSync(path.join(root,'docs/visual-index.json'),'utf8'));
const out=path.join(root,'test-results');
fs.mkdirSync(out,{recursive:true});
async function run(){
  const edge=process.platform==='win32'&&['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Microsoft/Edge/Application/msedge.exe'].some(p=>fs.existsSync(p));
  const channel=process.env.BROWSER_CHANNEL||(edge?'msedge':undefined);
  const browser=await chromium.launch({headless:true,...(channel?{channel}:{})});
  const context=await browser.newContext({viewport:{width:1440,height:1000},reducedMotion:'reduce'});
  const page=await context.newPage();
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url());});
  async function noOverflow(){
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Page overflow: '+page.url());
  }
  async function imagesLoaded(scope){
    await scope.locator('img').evaluateAll(async images=>{
      for(const i of images){i.loading='eager';await i.decode();}
    });
    assert.ok(await scope.locator('img').evaluateAll(images=>images.every(i=>i.complete&&i.naturalWidth>0)));
  }
  try{
    for(const s of inventory.schematics){
      await page.goto(base+'/chapters/'+s.chapter+'.html');
      const figure=page.locator('[data-schematic]');
      assert.equal(await figure.count(),1);
      if(inventory.supplementary_schematics.includes(s.chapter)){
        const extra=page.locator('[data-schematic-supplement]');
        assert.equal(await extra.getAttribute('open'),null);
        assert.equal(await figure.isVisible(),false);
        assert.equal(await page.locator('[data-textbook-figure]').isVisible(),true);
        await extra.locator(':scope >summary').click();
      }
      assert.equal(await figure.locator('xpath=ancestor::section[1]').getAttribute('id'),'section-'+s.section);
      await page.evaluate(()=>document.fonts.ready);
      const bounds=await figure.locator('svg').evaluate(svg=>{
        const box=svg.viewBox.baseVal;
        return [...svg.querySelectorAll('text')].map(t=>({text:t.textContent,b:t.getBBox()}))
          .filter(({b})=>b.x<0||b.y<0||b.x+b.width>box.width||b.y+b.height>box.height)
          .map(({text})=>text);
      });
      assert.deepEqual(bounds,[],'Clipped SVG text: '+s.chapter);
      const button=figure.locator('.diagram-toggle');
      assert.equal(await button.getAttribute('aria-pressed'),'false');
      await button.click();
      assert.equal(await button.getAttribute('aria-pressed'),'true');
      assert.ok(await figure.locator('.diagram-note').evaluateAll(notes=>notes.length>0&&notes.every(n=>getComputedStyle(n).visibility==='hidden')));
      assert.ok(await figure.locator('svg text:not(.diagram-note)').evaluateAll(labels=>labels.length>0&&labels.every(n=>getComputedStyle(n).visibility==='visible')));
      await button.click();
      assert.ok(await figure.locator('.diagram-note').evaluateAll(notes=>notes.every(n=>getComputedStyle(n).visibility==='visible')));
      await noOverflow();
    }
    console.log('PASS: all 36 structural diagrams have unclipped text, local placement and working hint controls.');
    for(const s of inventory.studies){
      await page.goto(base+'/chapters/'+s.chapter+'.html#study-'+s.key);
      const study=page.locator('[data-numerical-study="'+s.key+'"]');
      await imagesLoaded(study);
      assert.equal(await study.locator('.study-figure').count(),s.figures.filter(p=>p.endsWith('.png')).length);
      await study.locator('.study-reproduce>summary').click();
      await study.locator('.study-basis>summary').click();
      assert.ok(await study.locator('.study-basis math').count()>0);
      assert.ok(await study.locator('.study-basis a[href^="#derive-"]').count()>0);
      assert.equal(await study.locator('a[download]').count(),s.data.length);
      assert.match(await study.innerText(),/计算条件|原始数据/);
      await noOverflow();
    }
    console.log('PASS: all study figures decode; parameter/provenance links and raw-data disclosures work.');
    for(const r of inventory.textbook_figures){
      await page.goto(base+'/chapters/'+r.chapter+'.html#reference-'+r.key);
      const figure=page.locator('[data-textbook-figure="'+r.key+'"]');
      await imagesLoaded(figure);
      assert.match(await figure.innerText(),/CC BY-NC-SA 4\.0/);
      assert.match(await figure.innerText(),new RegExp(r.figure.replace(/[.()]/g,'\\$&')));
      assert.equal(await figure.locator('.textbook-credit a[href="'+r.source_url+'"]').count(),1);
      assert.equal(await figure.locator('xpath=ancestor::section[1]').getAttribute('id'),'section-'+r.section);
      await noOverflow();
      if(r.key==='openstax_9_29a')await figure.screenshot({path:path.join(out,'textbook-meissner-desktop.png')});
    }
    console.log('PASS: '+inventory.textbook_figure_count+' textbook figures decode with correct volume, section/figure, license and Chinese interpretation; foundation figures are primary.');
    for(const key of ['openstax_7_3','openstax_up1_16_29','openstax_9_9']){
      const r=inventory.textbook_figures.find(r=>r.key===key);
      await page.goto(base+'/chapters/'+r.chapter+'.html#reference-'+r.key);
      await imagesLoaded(page.locator('[data-textbook-figure]'));
      await page.locator('[data-textbook-figure]').screenshot({path:path.join(out,'foundation-'+key+'-desktop.png')});
      if(await page.locator('.reference-basis').count()){
        await page.locator('.reference-basis>summary').click();
        assert.ok(await page.locator('.reference-basis math').count()>0);
      }
    }
    for(const slug of ['29-kitaev-chain','32-honeycomb','34-xy-bkt']){
      const s=inventory.schematics.find(s=>s.chapter===slug)||inventory.schematics.find(s=>s.chapter.startsWith(slug.slice(0,2)+'-'));
      await page.goto(base+'/chapters/'+s.chapter+'.html#schematic-'+s.key);
      await page.locator('[data-schematic]').screenshot({path:path.join(out,'schematic-'+s.chapter+'-desktop.png')});
    }
    const qwz=inventory.studies.find(s=>s.model==='qwz');
    await page.goto(base+'/chapters/'+qwz.chapter+'.html#study-'+qwz.key);
    await imagesLoaded(page.locator('[data-numerical-study]'));
    await page.locator('.study-figure').last().screenshot({path:path.join(out,'study-qwz-desktop.png')});
    await page.setViewportSize({width:390,height:844});
    for(const s of inventory.schematics){
      await page.goto(base+'/chapters/'+s.chapter+'.html#schematic-'+s.key);
      await noOverflow();
      assert.ok(await page.locator('.schematic-scroll').evaluate(el=>el.scrollWidth>el.clientWidth));
    }
    for(const s of inventory.studies){
      await page.goto(base+'/chapters/'+s.chapter+'.html#study-'+s.key);
      await page.locator('.study-basis>summary').click();
      await noOverflow();
    }
    for(const r of inventory.textbook_figures){
      await page.goto(base+'/chapters/'+r.chapter+'.html#reference-'+r.key);
      await imagesLoaded(page.locator('[data-textbook-figure]'));
      await noOverflow();
    }
    await page.locator('[data-textbook-figure]').screenshot({path:path.join(out,'foundation-textbook-mobile.png')});
    const honey=inventory.schematics.find(s=>s.chapter.startsWith('32-'));
    await page.goto(base+'/chapters/'+honey.chapter+'.html#schematic-'+honey.key);
    await page.locator('[data-schematic]').screenshot({path:path.join(out,'schematic-honeycomb-mobile.png')});
    await page.locator('.schematic-scroll').evaluate(el=>el.scrollLeft=el.scrollWidth);
    assert.ok(await page.locator('.schematic-scroll').evaluate(el=>el.scrollLeft>0));
    await page.locator('[data-open-explorer]').click();
    assert.equal(await page.locator('#quiz-explorer').getAttribute('open'),'');
    await page.goto(base+'/models.html#study-gallery');
    await noOverflow();
    assert.equal(await page.locator('#study-gallery .model-gallery-card').count(),inventory.study_count);
    assert.equal(await page.locator('#schematic-gallery li').count(),36);
    await page.screenshot({path:path.join(out,'study-gallery-mobile.png')});
    console.log('PASS: all mobile chapters avoid page overflow; wide diagrams pan locally and open the related interactive graph.');
    await page.setViewportSize({width:1440,height:1000});
    await page.goto(base+'/book.html');
    assert.equal(await page.locator('[data-schematic]').count(),36);
    assert.equal(await page.locator('[data-numerical-study]').count(),6);
    assert.equal(await page.locator('[data-textbook-figure]').count(),inventory.textbook_figure_count);
    assert.equal(await page.locator('.study-figure').count(),inventory.study_figure_groups);
    const first=page.locator('[data-schematic]').first();
    await first.locator('button').click();
    await page.evaluate(()=>window.dispatchEvent(new Event('beforeprint')));
    await page.emulateMedia({media:'print'});
    assert.equal(await first.locator('button').isVisible(),false);
    assert.ok(await page.locator('.lesson-schematic .diagram-note').evaluateAll(notes=>notes.every(n=>getComputedStyle(n).visibility==='visible')));
    assert.equal(await page.locator('.study-basis[open]').count(),6);
    assert.equal(await page.locator('[data-schematic-supplement][open]').count(),7);
    await page.emulateMedia({media:'screen'});
    await page.evaluate(()=>window.dispatchEvent(new Event('afterprint')));
    assert.equal(await page.locator('[data-schematic-supplement][open]').count(),0);
    console.log('PASS: whole-book figures, print hint restoration and hidden print controls.');
    const offline=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:844}});
    await offline.setOffline(true);
    const local=await offline.newPage();
    await local.goto(pathToFileURL(path.join(root,'chapters',qwz.chapter+'.html')).href);
    assert.equal(await local.locator('[data-schematic]').count(),1);
    assert.ok(await local.locator('.diagram-note').evaluateAll(notes=>notes.every(n=>getComputedStyle(n).visibility==='visible')));
    assert.equal(await local.locator('.diagram-toggle').isVisible(),false);
    await imagesLoaded(local.locator('[data-numerical-study]'));
    await local.locator('.study-basis>summary').click();
    assert.ok(await local.locator('.study-basis math').count()>0);
    assert.ok(await local.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
    const foundation=inventory.textbook_figures.find(r=>r.key==='openstax_7_3');
    await local.goto(pathToFileURL(path.join(root,'chapters',foundation.chapter+'.html')).href);
    await imagesLoaded(local.locator('[data-textbook-figure]'));
    assert.equal(await local.locator('[data-schematic]').isVisible(),false);
    await local.locator('[data-schematic-supplement]>summary').click();
    assert.equal(await local.locator('[data-schematic]').isVisible(),true);
    await local.screenshot({path:path.join(out,'figures-offline-mobile.png')});
    const reference=inventory.textbook_figures[0];
    await local.goto(pathToFileURL(path.join(root,'chapters',reference.chapter+'.html')).href);
    await imagesLoaded(local.locator('[data-textbook-figure]'));
    assert.match(await local.locator('.textbook-credit').innerText(),/CC BY-NC-SA/);
    assert.ok(await local.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
    await offline.close();
    assert.deepEqual(errors,[]);
    console.log('PASS: diagrams and actual numerical plots remain readable offline without JavaScript.');
  }finally{await browser.close();}
}
run().catch(e=>{console.error(e);process.exitCode=1;});
