// Secret scan plus required-file check. Run before every commit.
import fs from 'node:fs';import {execSync} from 'node:child_process';
const files=execSync('git ls-files -co --exclude-standard',{encoding:'utf8'}).trim().split('\n');let bad=0;
const rx=[/mesa-s1-[A-Za-z0-9]{8,}/,/gh[pousr]_[A-Za-z0-9]{20,}/,/github_pat_[A-Za-z0-9_]{20,}/,/\bbn-[a-f0-9]{16,}/,/Bearer (?!<)[A-Za-z0-9._-]{12,}/];
for(const f of files){if(!fs.existsSync(f))continue;const t=fs.readFileSync(f,'latin1');for(const r of rx)if(r.test(t)){bad++;console.log('SECRET?',f,r.source)}}
for(const f of ['README.md','agent/system-prompt.txt','tools/verify_account.json','tools/check_outage.json','tools/run_line_test.json','tools/raise_ticket.json','evals/evaluation-set.csv','evals/test-log.csv','docs/architecture.md','docs/one-pager.md','presentation/airtel-resolve-ai-pitch.pptx'])if(!files.includes(f)){bad++;console.log('MISSING',f)}
console.log(`${files.length} files scanned, ${bad} problems`);process.exit(bad?1:0);
