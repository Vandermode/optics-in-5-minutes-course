import {t} from './language.js';
import {renderPlots} from './plots.js';
const $=id=>document.getElementById(id);
const config=JSON.parse($('lesson-config').textContent),state={...config.defaults},controls=config.controls;
const params=new URL(location.href).searchParams;
for(const control of controls){const el=$(control.id),raw=params.get(control.id);if(raw!==null){if(control.type==='select'){if(control.options.some(o=>String(o.value)===raw))state[control.id]=raw;}else{const n=Number(raw);if(Number.isFinite(n))state[control.id]=Math.max(control.min,Math.min(control.max,n));}}el.value=state[control.id];state[control.id]=control.type==='select'?el.value:Number(el.value);}
let worker=null,result=null,running=false,runId=0,model=null,redrawPending=false;
function labels(){for(const control of controls){const output=$(control.id+'-value');if(output)output.textContent=Number(state[control.id]).toFixed(control.digits??0)+(control.unit?' '+t(control.unit):'');}}
function show(next){if(!next||!Array.isArray(next.plots))throw new Error('The calculation returned no plots.');result=next;renderPlots($('plots'),next);
  const equation = $('fringe-equation');
  if (next.fringe && equation) {
    for (const field of equation.querySelectorAll('[data-fringe]')) {
      const value = next.fringe[field.dataset.fringe];
      field.textContent = (Math.abs(value) < 0.0005 ? 0 : value).toFixed(3);
    }
    const {background, interference, total} = next.fringe;
    const sign = interference < -0.0005 ? ' − ' : ' + ';
    // Use ≈ only if rounding the displayed terms changes the last digit of the sum.
    const roundedSum = Number(background.toFixed(3)) + Number(interference.toFixed(3));
    const relation = roundedSum.toFixed(3) === total.toFixed(3) ? ' = ' : ' ≈ ';
    equation.querySelector('[data-fringe-sum]').textContent =
      background.toFixed(3) + sign + Math.abs(interference).toFixed(3) + relation + total.toFixed(3);
    equation.hidden = false;
    for (const output of document.querySelectorAll('[data-lab-readout]')) {
      output.value = next.fringe[output.dataset.labReadout].toFixed(3);
    }
    document.dispatchEvent(new Event('course:lab-result'));
  }
  $('metrics').replaceChildren(...(next.metrics||[]).map(m=>{const d=document.createElement('div');d.className='metric';const a=document.createElement('span'),b=document.createElement('strong'),c=document.createElement('small');a.textContent=t(m.label);b.textContent=t(m.value);c.textContent=t(m.help||'');d.append(a,b,c);return d;}));$('run-note').textContent=t(next.note||'');$('run-note').classList.toggle('error',!!next.warning);}
function stop(message='Calculation stopped. The last computed frame is shown.'){runId++;if(worker)worker.terminate();worker=null;running=false;$('cancel').disabled=true;$('run').disabled=false;$('status').textContent=t(message);}
async function run(){stop('Calculating…');$('status').classList.remove('error');labels();const id=runId;running=true;$('run').disabled=true;$('cancel').disabled=!config.worker;try{if(config.worker){worker=new Worker(new URL('./worker.js',import.meta.url),{type:'module'});worker.onmessage=({data})=>{if(id!==runId)return;if(data.type==='error'){stop('Calculation failed: '+data.message);$('status').classList.add('error');return;}show(data.result);if(data.type==='done')stop('Calculation complete.');};worker.onerror=e=>stop('Calculation failed: '+e.message);worker.postMessage({model:new URL('./model.js',location.href).href,state});}else{model??=await import(new URL('./model.js',location.href).href);const next=await model.compute(state);if(id===runId){show(next);stop('Calculation complete.');}}}catch(error){stop('Calculation failed: '+error.message);$('status').classList.add('error');}}
for(const control of controls)$(control.id).addEventListener('input',()=>{state[control.id]=control.type==='select'?$(control.id).value:Number($(control.id).value);labels();if(config.worker){stop('Settings changed. Select Run to calculate.');}else if(!redrawPending){$('status').textContent=t('Calculating…');redrawPending=true;requestAnimationFrame(()=>{redrawPending=false;run();});}});
$('run').addEventListener('click',run);$('cancel').addEventListener('click',()=>stop());
$('reset').addEventListener('click',()=>{Object.assign(state,config.defaults);for(const c of controls)$(c.id).value=state[c.id];run();});
for(const b of document.querySelectorAll('[data-preset]'))b.addEventListener('click',()=>{Object.assign(state,config.defaults,config.presets[Number(b.dataset.preset)].values);for(const c of controls)$(c.id).value=state[c.id];run();});
$('copy-link').addEventListener('click',async()=>{const u=new URL(location.href);u.search='';for(const c of controls)u.searchParams.set(c.id,state[c.id]);u.hash='lab';try{await navigator.clipboard.writeText(u.href);$('share-status').textContent=t('Experiment link copied.');}catch{$('share-status').replaceChildren();const a=document.createElement('a');a.href=u.href;a.textContent=t('Open this experiment link, then copy its address.');$('share-status').append(a);}});
$('download-plot').addEventListener('click',()=>{const canvas=$('plots').querySelector('canvas');if(!canvas)return;const a=$('plot-download');a.href=canvas.toDataURL('image/png');a.download=config.id.toLowerCase()+'-experiment.png';a.hidden=false;a.click();});
$('quiz').addEventListener('submit',event=>{event.preventDefault();let correct=0;config.quiz.forEach((q,i)=>{const answer=new FormData($('quiz')).get('q'+i),ok=answer===String(q.answer),p=$('feedback-'+i);correct+=ok;p.textContent=t(answer===null?'Choose an answer.':ok?'Correct.':'Try again.')+' '+t(q.explanation);p.classList.toggle('wrong',!ok);});$('quiz-status').textContent=t('{correct} of {total} correct. Read the reasoning above.',{correct,total:config.quiz.length});});
addEventListener('resize',()=>{if(result)renderPlots($('plots'),result);});
addEventListener('course:language-change',({detail})=>{for(const c of controls)detail.url.searchParams.set(c.id,state[c.id]);});
addEventListener('pagehide',()=>{if(worker)worker.terminate();});
labels();run();
