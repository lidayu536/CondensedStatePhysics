/* Focused regression checks for derivation navigation, steps and print fallback. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'..');
const base=process.env.BASE_URL || 'http://127.0.0.1:8000';
const inventory=JSON.parse(fs.readFileSync(path.join(root,'docs/formula-origins.json'),'utf8'));
const instanceCount=inventory.sections.reduce((sum,row)=>sum+row.inline.reduce((n,group)=>n+group.units.length,0),0);
async function run(){
  const edge=process.platform==='win32' && ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Microsoft/Edge/Application/msedge.exe'].some(p=>fs.existsSync(p));
  const channel=process.env.BROWSER_CHANNEL || (edge?'msedge':undefined);
  const browser=await chromium.launch({headless:true,...(channel?{channel}:{})});
  const context=await browser.newContext({viewport:{width:1440,height:1000}});
  const page=await context.newPage();
  const errors=[];
  page.on('pageerror',error=>errors.push(error.message));
  page.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url());});
  async function noOverflow(){assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Page overflow: '+page.url());}
  try{
    const chapters=[...new Set(inventory.sections.map(row=>row.chapter))];
    for(const slug of chapters){
      await page.goto(base+'/chapters/'+slug+'.html');
      const issues=await page.evaluate(()=>{
        const errors=[];
        if(document.querySelector('.derivation-gallery'))errors.push('separate gallery remains');
        for(const card of document.querySelectorAll('.derivation-card')){
          const section=card.closest('section');
          if(!section || !/^(section-\d+|example)$/.test(section.id))errors.push('card outside lesson result: '+card.id);
          if(card.open)errors.push('card not initially collapsed: '+card.id);
          const expected=card.dataset.derivationMode==='reference'?1:card.querySelectorAll('[data-prior-result]').length;
          const recalls=card.querySelectorAll('.derivation-recalled');
          if(recalls.length!==expected)errors.push('missing result restatement: '+card.id);
          for(const recall of recalls){
            if(!recall.querySelector('.katex-display math annotation[encoding="application/x-tex"]'))errors.push('missing rendered input formula: '+card.id);
          }
        }
        for(const equation of document.querySelectorAll('.lesson > section > .katex-display')){
          const next=equation.nextElementSibling;
          if(!next || !next.matches('.katex-display, .derivation-inline'))errors.push('formula without adjacent collapsible derivation');
        }
        return errors;
      });
      assert.deepEqual(issues,[],slug);
    }
    console.log('PASS: all 36 chapters keep derivations beside their results and restate rendered input formulas at every earlier-result citation and local application.');
    await page.goto(base+'/derivations.html');
    const units=await page.locator('.derivation-index-group li').count();
    assert.equal(units,inventory.units);
    await page.getByRole('link',{name:'Debye 热容的归一化、积分与 T³ 系数',exact:true}).click();
    assert.match(page.url(),/07-phonons.html#derive-debye$/);
    assert.equal(await page.locator('#derive-debye').getAttribute('open'),'');
    await page.goto(base+'/reference.html');
    await page.locator('.formula-item').filter({has:page.getByRole('heading',{name:'电子热容',exact:true})}).getByRole('link').click();
    assert.match(page.url(),/08-fermi-gas.html#derive-sommerfeld$/);
    assert.equal(await page.locator('#derive-sommerfeld').getAttribute('open'),'');
    await page.goto(base+'/chapters/08-fermi-gas.html#section-3');
    const sommerfeld=page.locator('#derive-sommerfeld');
    if(await sommerfeld.getAttribute('open')!==null)await sommerfeld.locator('summary').click();
    assert.equal(await sommerfeld.getAttribute('open'),null);
    await page.locator('#section-3').evaluate(el=>window.scrollTo(0,window.scrollY+el.getBoundingClientRect().top-90));
    await page.screenshot({path:path.join(root,'test-results/derivation-inline-collapsed-desktop.png')});
    await page.goto(base+'/chapters/06-vibrations.html#section-1');
    const repeated=page.locator('#section-1 [data-derivation-unit="mono"]');
    assert.equal(await repeated.getAttribute('open'),null);
    const originalURL=page.url();
    await repeated.locator('summary').click();
    assert.equal(page.url(),originalURL);
    assert.equal(await repeated.getAttribute('data-derivation-mode'),'reference');
    assert.equal(await repeated.locator('.derivation-step').count(),0);
    assert.equal(await repeated.locator('.derivation-step-tools').count(),0);
    assert.equal(await repeated.locator('.derivation-recalled .katex-display:visible').count(),1);
    assert.match(await repeated.locator('.derivation-recalled annotation').textContent(),/M\\ddot u_j=K/);
    assert.match(await repeated.locator('.derivation-application').textContent(),/代入平面波/);
    assert.equal(await repeated.locator('.derivation-source').getAttribute('href'),'#derive-mono');
    assert.equal(await page.locator('#derive-mono').getAttribute('open'),null);
    await repeated.scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(root,'test-results/derivation-recalled-desktop.png')});
    await repeated.locator('.derivation-source').click();
    assert.match(page.url(),/#derive-mono$/);
    assert.equal(await page.locator('#derive-mono').getAttribute('open'),'');
    await page.screenshot({path:path.join(root,'test-results/derivation-reuse-desktop.png')});
    await page.goto(base+'/chapters/17-superconductivity.html#derive-bcs');
    const card=page.locator('#derive-bcs');
    assert.equal(await card.getAttribute('open'),'');
    assert.equal(await card.locator('[data-prior-result]').count(),2);
    assert.equal(await card.locator('.derivation-prior .derivation-recalled .katex-display:visible').count(),2);
    assert.match(await card.locator('[data-prior-result="02-quantum/mixing"] annotation').textContent(),/E_1\+E_2/);
    assert.match(await card.locator('.derivation-prior').textContent(),/E₁=ξ/);
    assert.match(await card.locator('.derivation-step').first().textContent(),/舍去/);
    assert.equal(await card.locator('[data-prior-result="02-quantum/mixing"] a').getAttribute('href'),'../chapters/02-quantum.html#derive-mixing');
    const count=await card.locator('.derivation-step').count();
    assert.equal(await card.locator('.derivation-outline a').count(),count);
    assert.equal(await card.locator('.derivation-symbols dt').count(),4);
    assert.equal(await card.locator('.calculation-line').count(),9);
    await card.getByRole('button',{name:'逐步推演',exact:true}).click();
    assert.equal(await card.locator('.derivation-step:visible').count(),1);
    assert.equal(await card.getByRole('button',{name:'上一步',exact:true}).isDisabled(),true);
    for(let i=2;i<=count;i++){
      await card.getByRole('button',{name:'下一步',exact:true}).click();
      assert.equal(await card.locator('.derivation-step:visible').count(),i);
    }
    assert.equal(await card.getByRole('button',{name:'下一步',exact:true}).isDisabled(),true);
    await card.getByRole('button',{name:'上一步',exact:true}).click();
    assert.equal(await card.locator('.derivation-step:visible').count(),count-1);
    await card.getByRole('button',{name:'显示全部步骤',exact:true}).click();
    assert.equal(await card.locator('.derivation-step:visible').count(),count);
    await card.getByRole('button',{name:'逐步推演',exact:true}).click();
    await card.locator('.derivation-outline a').last().click();
    await page.waitForFunction(()=>document.querySelectorAll('#derive-bcs .derivation-step:not([hidden])').length===6);
    assert.match(page.url(),/#derive-bcs-step-6$/);
    await card.locator('.derivation-outline a').first().click();
    await page.waitForFunction(()=>document.querySelectorAll('#derive-bcs .derivation-step:not([hidden])').length===1);
    assert.equal(await card.locator('.calculation-line:visible').count(),3);
    await card.getByRole('button',{name:'显示全部步骤',exact:true}).click();
    await page.getByRole('button',{name:'收起本章全部推导',exact:true}).click();
    assert.equal(await page.locator('.derivation-card[open]').count(),0);
    const sameURL=page.url();
    await card.locator('summary').focus();
    await page.keyboard.press('Enter');
    assert.equal(await card.getAttribute('open'),'');
    assert.equal(page.url(),sameURL);
    assert.equal(await card.evaluate(el=>el.closest('section').id),'section-1');
    await page.getByRole('button',{name:'展开本章全部推导',exact:true}).click();
    assert.equal(await page.locator('.derivation-card:not([open])').count(),0);
    await noOverflow();
    await card.scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(root,'test-results/derivation-desktop.png')});
    await card.locator('.derivation-step').nth(1).evaluate(el=>el.scrollIntoView({block:'start'}));
    await page.screenshot({path:path.join(root,'test-results/derivation-calculation-desktop.png')});
    console.log(`PASS: ${units} stable index destinations, exact formula links, compact local applications and earlier-result links, keyboard opening, sequential controls and chapter expand/collapse.`);

    await page.setViewportSize({width:390,height:844});
    await page.goto(base+'/chapters/06-vibrations.html#derive-mono-at-section-1-formula-0');
    const mobileRecall=page.locator('#derive-mono-at-section-1-formula-0');
    assert.equal(await mobileRecall.locator('.derivation-recalled .katex-display:visible').count(),1);
    assert.equal(await page.locator('#derive-mono').getAttribute('open'),null);
    await page.waitForFunction(()=>{const r=document.getElementById('derive-mono-at-section-1-formula-0').getBoundingClientRect();return r.top>=60 && r.top<200;});
    await noOverflow();
    await page.screenshot({path:path.join(root,'test-results/derivation-recalled-mobile.png')});
    await page.goto(base+'/chapters/07-phonons.html#derive-debye-step-2');
    assert.equal(await page.locator('#derive-debye').getAttribute('open'),'');
    const debyeStep=page.locator('#derive-debye-step-2');
    assert.equal(await debyeStep.locator('.calculation-line:visible').count(),3);
    await page.waitForFunction(()=>{const r=document.getElementById('derive-debye-step-2').getBoundingClientRect();return r.top>=140 && r.top<250;});
    await noOverflow();
    await page.screenshot({path:path.join(root,'test-results/derivation-fine-mobile.png')});
    await page.goto(base+'/chapters/08-fermi-gas.html#section-3');
    await page.locator('#section-3').evaluate(el=>window.scrollTo(0,window.scrollY+el.getBoundingClientRect().top-90));
    await noOverflow();
    await page.screenshot({path:path.join(root,'test-results/derivation-inline-collapsed-mobile.png')});
    for(const file of ['06-vibrations','14-interactions','17-superconductivity','26-transverse-ising','30-hubbard-chain','33-ising-monte-carlo','35-chern-models']){
      await page.goto(base+'/chapters/'+file+'.html#derivations');
      await page.getByRole('button',{name:'展开本章全部推导',exact:true}).click();
      await noOverflow();
      assert.equal(await page.locator('.derivation-card:not([open])').count(),0);
    }
    await page.goto(base+'/chapters/17-superconductivity.html#derive-bcs');
    await page.waitForFunction(()=>{const c=document.getElementById('derive-bcs');return c.open && c.getBoundingClientRect().top>=60 && c.getBoundingClientRect().top<200;});
    await page.screenshot({path:path.join(root,'test-results/derivation-mobile.png')});
    await page.goto(base+'/chapters/33-ising-monte-carlo.html#derive-magnetization');
    await page.waitForFunction(()=>{const c=document.getElementById('derive-magnetization');return c.open && c.getBoundingClientRect().top>=60 && c.getBoundingClientRect().top<200;});
    await page.screenshot({path:path.join(root,'test-results/derivation-ising-mobile.png')});
    console.log('PASS: expanded derivations and long equations retain mobile page width in seven representative chapters.');

    await page.setViewportSize({width:1440,height:1000});
    await page.goto(base+'/book.html#06-vibrations-derive-mono-at-section-1-formula-0');
    const bookReference=page.locator('[id="06-vibrations-derive-mono-at-section-1-formula-0"]');
    assert.equal(await bookReference.getAttribute('open'),'');
    assert.equal(await bookReference.locator('.derivation-source').getAttribute('href'),'#06-vibrations-derive-mono');
    await bookReference.locator('.derivation-source').click();
    assert.equal(await page.locator('[id="06-vibrations-derive-mono"]').getAttribute('open'),'');
    await page.goto(base+'/book.html#17-superconductivity-derive-bcs');
    const bookCard=page.locator('[id="17-superconductivity-derive-bcs"]');
    const bookChapter=page.locator('.book-chapter').filter({has:bookCard});
    const openElsewhere=await page.locator('.derivation-card[open]').count()-await bookChapter.locator('.derivation-card[open]').count();
    await bookChapter.getByRole('button',{name:'展开本章全部推导',exact:true}).click();
    assert.equal(await page.locator('.derivation-card[open]').count(),openElsewhere+await bookChapter.locator('.derivation-card').count());
    await bookCard.getByRole('button',{name:'逐步推演',exact:true}).click();
    assert.equal(await bookCard.locator('.derivation-step:visible').count(),1);
    await page.evaluate(()=>window.dispatchEvent(new Event('beforeprint')));
    await page.emulateMedia({media:'print'});
    assert.equal(await page.locator('.derivation-card').count(),instanceCount);
    assert.equal(await page.locator('[data-derivation-primary="true"]').count(),units);
    assert.equal(await page.locator('.derivation-card:not([open])').count(),0);
    assert.equal(await bookCard.locator('.derivation-step:visible').count(),await bookCard.locator('.derivation-step').count());
    assert.equal(await page.locator('.calculation-line:visible').count(),inventory.calculation_lines);
    const recalledCount=inventory.sections.reduce((sum,row)=>sum+row.inline.reduce((n,group)=>n+group.units.reduce((m,item)=>m+(item.primary?item.inputs.length:1),0),0),0);
    assert.equal(await page.locator('.derivation-recalled .katex-display:visible').count(),recalledCount);
    assert.equal(await bookCard.locator('.derivation-step-tools').isVisible(),false);
    await page.evaluate(()=>window.dispatchEvent(new Event('afterprint')));
    await page.emulateMedia({media:'screen'});
    assert.equal(await bookCard.locator('.derivation-step:visible').count(),1);
    console.log('PASS: full-book print expands all derivations and restores every step, preserving the reader state afterward.');

    const noScript=await browser.newContext({javaScriptEnabled:false,offline:true,viewport:{width:1280,height:900}});
    const offline=await noScript.newPage();
    await offline.goto(pathToFileURL(path.join(root,'chapters/17-superconductivity.html')).href);
    const fallback=offline.locator('#derive-bcs');
    await fallback.locator('summary').click();
    assert.equal(await fallback.locator('.derivation-step:visible').count(),count);
    assert.ok(await fallback.locator('math').count()>=count);
    assert.equal(await fallback.locator('.derivation-step-tools').isVisible(),false);
    assert.equal(await fallback.locator('.calculation-line:visible').count(),9);
    await fallback.locator('.derivation-outline a').nth(1).click();
    assert.match(offline.url(),/#derive-bcs-step-2$/);
    await offline.goto(pathToFileURL(path.join(root,'chapters/06-vibrations.html')).href);
    const reuseFallback=offline.locator('#section-1 [data-derivation-mode="reference"]');
    await reuseFallback.locator('summary').click();
    assert.equal(await reuseFallback.locator('.derivation-recalled .katex-display:visible').count(),1);
    assert.equal(await reuseFallback.locator('.derivation-application').isVisible(),true);
    assert.equal(await reuseFallback.locator('.derivation-source').getAttribute('href'),'#derive-mono');
    await reuseFallback.locator('.derivation-source').click();
    const firstFallback=offline.locator('#derive-mono');
    await firstFallback.locator('summary').click();
    assert.equal(await firstFallback.locator('.derivation-step:visible').count(),3);
    await noScript.close();
    assert.deepEqual(errors,[]);
    console.log('PASS: all derivation text and pre-rendered formulas remain readable offline with scripts disabled.');
  }finally{await browser.close();}
}
run().catch(error=>{console.error(error);process.exitCode=1;});
