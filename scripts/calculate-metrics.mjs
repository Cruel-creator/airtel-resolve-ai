// Metrics from evals/test-log.csv. Tests that were not run never enter the pass-rate denominator.
import fs from 'node:fs';
const parse=t=>{const R=[];let r=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c==='"'&&t[i+1]==='"'){f+='"';i++}else if(c==='"')q=false;else f+=c}else if(c==='"')q=true;else if(c===','){r.push(f);f=''}else if(c==='\n'){r.push(f.replace(/\r$/,''));R.push(r);r=[];f=''}else f+=c}if(f||r.length){r.push(f);R.push(r)}return R};
const [h,...rows]=parse(fs.readFileSync(new URL('../evals/test-log.csv',import.meta.url),'utf8'));
const g=(r,k)=>r[h.indexOf(k)]?.trim();const run=rows.filter(r=>/^(pass|fail)$/i.test(g(r,'pass_fail')));
const pass=run.filter(r=>/^pass$/i.test(g(r,'pass_fail'))).length;
const st=k=>{const v=run.map(r=>g(r,k)).filter(Boolean).map(Number).filter(Number.isFinite).sort((a,b)=>a-b);if(!v.length)return'no data';const m=v.length%2?v[(v.length-1)/2]:(v[v.length/2-1]+v[v.length/2])/2;return`n=${v.length} median=${m} p95=${v[Math.ceil(.95*v.length)-1]} worst=${v.at(-1)}`};
console.log(`Coverage: ${run.length}/${rows.length} run`);console.log(run.length?`Pass rate: ${pass}/${run.length} (${(100*pass/run.length).toFixed(0)}%)`:'Pass rate: no tests run yet');
for(const k of['first_audio_latency_ms','tool_latency_ms','call_cost'])console.log(k+': '+st(k));
