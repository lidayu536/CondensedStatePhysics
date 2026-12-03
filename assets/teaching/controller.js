(function(){
  'use strict';
  const M=window.TeachingModels,R=window.TeachingRender;
  if(!M||!R)return;
  document.querySelectorAll('[data-teaching]').forEach(panel=>{
    const topic=panel.dataset.teaching,spec=M.registry[topic];
    panel.querySelectorAll('input,button').forEach(control=>control.disabled=false);
    const inputs=[...panel.querySelectorAll('[data-teaching-param]')];
    function update(){
      const values={};
      inputs.forEach(input=>{values[input.dataset.teachingParam]=Number(input.value);input.closest('label').querySelector('output').value=M.format(Number(input.value));});
      const data=M.evaluate(topic,values);
      panel.querySelector('.teaching-chart').innerHTML=R.chart(data,spec.title);
      panel.querySelector('.teaching-legend').innerHTML=R.legend(data);
      panel.querySelector('.teaching-data tbody').innerHTML=R.table(data);
      panel.querySelector('.teaching-readout').textContent=data.readout;
      panel.querySelector('.teaching-feedback').textContent='';
    }
    inputs.forEach(input=>input.addEventListener('input',update));
    panel.querySelector('.teaching-reset').addEventListener('click',()=>{inputs.forEach(input=>input.value=input.defaultValue);update();});
    panel.querySelector('.teaching-compare').addEventListener('click',()=>{
      const prediction=panel.querySelector('.teaching-reflection input').value.trim();
      panel.querySelector('.teaching-feedback').textContent=prediction?`你的记录：“${prediction}”。当前计算：${panel.querySelector('.teaching-readout').textContent} 请比较方向、倍数和模型条件；这里保存的是本页思考记录，不自动判定自由文本正确与否。`:'先写一句预测或观察，再对照图、公式和当前读数。';
    });
  });
})();
