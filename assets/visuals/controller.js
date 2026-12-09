(function(){
  'use strict';
  document.querySelectorAll('[data-schematic]').forEach(figure=>{
    const button=figure.querySelector('.diagram-toggle');
    button.hidden=false;
    button.addEventListener('click',()=>{
      const off=button.getAttribute('aria-pressed')!=='true';
      button.setAttribute('aria-pressed',String(off));
      figure.dataset.labels=off?'off':'on';
      button.textContent=off?'显示辅助提示':'隐藏辅助提示';
    });
  });
  document.querySelectorAll('[data-open-explorer]').forEach(link=>link.addEventListener('click',()=>{
    const target=document.getElementById(link.hash.slice(1));
    if(target && target.tagName==='DETAILS')target.open=true;
  }));
  function revealSupplement(){
    let id;
    try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}
    const target=document.getElementById(id);
    const supplement=target && target.closest('[data-schematic-supplement]');
    if(supplement && !supplement.open){
      supplement.open=true;
      target.scrollIntoView({block:'start'});
    }
  }
  window.addEventListener('hashchange',revealSupplement);
  revealSupplement();
})();
