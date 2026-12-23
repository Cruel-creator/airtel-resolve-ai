// Checks the four Bolna tool files against the assignment's API contract.
import fs from 'node:fs';
const B='https://api-production-ace1b4c4.up.railway.app/v1/telecom/';
const C={verify_account:['GET','accounts',['mobile','account_last4']],check_outage:['GET','outages',['pincode']],run_line_test:['POST','line-test',['mobile']],raise_ticket:['POST','tickets',['mobile','issue','priority','summary']]};
let bad=0,n=0;const ok=(c,m)=>{n++;if(!c){bad++;console.log('FAIL',m)}};
for(const [t,[m,p,ps]] of Object.entries(C)){
 const j=JSON.parse(fs.readFileSync(new URL(`../tools/${t}.json`,import.meta.url)));
 ok(j.name===t,t+' name');ok(j.key==='custom_task',t+' key');ok(j.description?.length>40,t+' description');ok(j.pre_call_message,t+' pre_call_message');
 ok(j.value.method===m,t+' method');ok(j.value.url===B+p,t+' url');ok(j.value.api_token==='Bearer <MESA_CLASS_KEY>',t+' must use the placeholder key');
 ok(JSON.stringify(j.parameters.required)===JSON.stringify(ps),t+' required');
 ok(Object.keys(j.parameters.properties).join()===ps.join(),t+' properties');
 for(const k of ps)ok(j.value.param[k]===`%(${k})s`,`${t} placeholder ${k}`);
}
console.log(`${n-bad}/${n} tool checks passed`);process.exit(bad?1:0);
