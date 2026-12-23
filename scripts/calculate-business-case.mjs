// Business case from business/assumptions.csv. All money in INR.
import fs from 'node:fs';
const L=fs.readFileSync(new URL('../business/assumptions.csv',import.meta.url),'utf8').trim().split('\n').slice(1).map(l=>l.split(','));
export function calc(col){
 const a=Object.fromEntries(L.map(r=>[r[0],+r[col]]));
 const eligible=a.homes_customers*a.monthly_contact_rate*a.internet_issue_share*a.eligibility_rate;
 const ai=a.ai_minutes_per_call*(a.ai_bundle_per_min+a.platform_fee_per_min+a.telephony_per_min);
 const esc=a.human_cost_per_call*a.escalated_human_cost_factor;
 const now=eligible*a.human_cost_per_call, then=eligible*ai+eligible*(1-a.containment_rate)*esc+a.fixed_monthly_cost, save=now-then;
 return{eligible_calls:Math.round(eligible),human_cost_per_call:a.human_cost_per_call,ai_cost_per_call:+ai.toFixed(2),current_monthly:Math.round(now),ai_assisted_monthly:Math.round(then),monthly_saving:Math.round(save),saving_pct:+(100*save/now).toFixed(1),annualised_saving:Math.round(save*12),payback_months:save>0?+(a.one_time_cost/save).toFixed(1):'not achieved',cost_per_contained_call:+(then/(eligible*a.containment_rate)).toFixed(2),break_even_containment_pct:+(100*(1-(a.human_cost_per_call-ai-a.fixed_monthly_cost/eligible)/esc)).toFixed(1)};
}
const r={conservative:calc(2),base:calc(3),optimistic:calc(4)};console.table(r);
fs.writeFileSync(new URL('../business/results.json',import.meta.url),JSON.stringify(r,null,1)+'\n');
