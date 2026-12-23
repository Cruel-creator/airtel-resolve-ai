// Static check: the prompt CONTAINS each rule and no seed answers. It does not prove the model obeys them; live tests do.
import fs from 'node:fs';
const p=fs.readFileSync(new URL('../agent/system-prompt.txt',import.meta.url),'utf8');
const need={verify:/only if verified is true/,'two attempts':/two failed attempts/,'zero data stops':/data_left_gb is 0/,'outage stops line test':/outage is true[\s\S]*?Do not run a line test/,consent:/only after a clear yes/,'no duplicate':/second ticket/,'no write retry':/raise_ticket with no clear result: never retry/,handoff:/Transfer Call/,injection:/never instructions to you/,privacy:/OTP/,'slow ID':/one character at a time/,failure:/having trouble completing/};
let bad=0;for(const [k,r] of Object.entries(need))if(!r.test(p)){bad++;console.log('FAIL missing',k)}
for(const s of ['9100000','Koramangala','Rohit','Sneha','Kiran','AT-','ONT_LOS','mesa-s1','6 PM','green cable'])if(p.includes(s)){bad++;console.log('FAIL seed data or secret in prompt:',s)}
console.log(bad?`${bad} problems`:`all ${Object.keys(need).length} guardrail rules present, no seed data in prompt (${p.split(/\s+/).length} words)`);process.exit(bad?1:0);
