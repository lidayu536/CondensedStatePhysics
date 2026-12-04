/* Progressive enhancement: all authored steps remain readable without JS. */
(function () {
  'use strict';
  const cards=[...document.querySelectorAll('.derivation-card')];
  const states=new Map();
  cards.forEach(card=>{
    const tools=card.querySelector('.derivation-step-tools');
    if(!tools)return; // Local applications link back to full steps.
    const steps=[...card.querySelectorAll('.derivation-step')];
    const mode=tools.querySelector('[data-step-mode]');
    const prev=tools.querySelector('[data-step-prev]');
    const next=tools.querySelector('[data-step-next]');
    const output=tools.querySelector('output');
    const state={sequential:false,index:0};
    function paint(){
      steps.forEach((step,i)=>{step.hidden=state.sequential && i>state.index;});
      mode.textContent=state.sequential?'显示全部步骤':'逐步推演';
      mode.setAttribute('aria-pressed',String(state.sequential));
      prev.hidden=next.hidden=!state.sequential;
      prev.disabled=state.index===0;
      next.disabled=state.index===steps.length-1;
      output.textContent=state.sequential?`已展开 ${state.index+1} / ${steps.length} 步`:`共 ${steps.length} 步`;
    }
    mode.addEventListener('click',()=>{state.sequential=!state.sequential;state.index=0;paint();});
    function move(delta){
      state.index=Math.max(0,Math.min(steps.length-1,state.index+delta));
      paint();steps[state.index].scrollIntoView({block:'start'});
    }
    prev.addEventListener('click',()=>move(-1));
    next.addEventListener('click',()=>move(1));
    tools.hidden=false;
    states.set(card,{state,paint,steps});
    paint();
  });
  document.querySelectorAll('.derivation-toolbar').forEach(toolbar=>{
    const chapter=toolbar.closest('.lesson, .book-chapter');
    toolbar.querySelector('.derivation-controls').hidden=false;
    toolbar.querySelector('[data-derive-expand]').addEventListener('click',()=>{
      chapter.querySelectorAll('.derivation-card').forEach(card=>{
        card.open=true;
        const entry=states.get(card);
        if(entry){entry.state.sequential=false;entry.paint();}
      });
    });
    toolbar.querySelector('[data-derive-collapse]').addEventListener('click',()=>{
      chapter.querySelectorAll('.derivation-card').forEach(card=>{card.open=false;});
    });
  });
  function revealTarget(){
    let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}
    const target=document.getElementById(id);
    if(!target)return;
    const card=target.closest('.derivation-card');
    if(!card)return;
    card.open=true;
    const entry=states.get(card);
    if(entry && target.classList.contains('derivation-step') && entry.state.sequential){
      entry.state.index=entry.steps.indexOf(target);entry.paint();
    }
    requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  window.addEventListener('hashchange',revealTarget);
  // Clicking the current hash again also reopens a card that was collapsed.
  document.addEventListener('click',event=>{
    const link=event.target.closest('a[href^="#"]');
    if(link && link.hash===location.hash)setTimeout(revealTarget,0);
  });
  revealTarget();
  window.addEventListener('load',()=>{
    if(document.fonts)document.fonts.ready.then(revealTarget);
    else revealTarget();
  },{once:true});
  // CSS shows all steps while printing; do not change the reader's step state.
})();
