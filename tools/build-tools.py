"""Writes the four sanitized Bolna tool JSON files. The real class key is added only inside Bolna."""
import json, pathlib
B = "https://api-production-ace1b4c4.up.railway.app/v1/telecom/"
M = "Caller's verified 10-digit mobile number, digits only."
TOOLS = [
 ("verify_account","GET","accounts","Thank you. One moment while I check your account.",
  "Use this first, as soon as the caller has told you their mobile number and the last 4 digits of their account number. It verifies them and returns their plan and data usage. If verified is false, ask for the last 4 digits again. Use no other tool until verified is true.",
  {"mobile":"Caller's 10-digit mobile number, digits only, without +91.","account_last4":"Last 4 digits of the account number, as text. Keep leading zeros."}),
 ("check_outage","GET","outages","Let me check whether there's a network issue in your area.",
  "Use this when the caller reports no internet or a slow connection, after verify_account returned verified true and data left is more than 0, with the pincode from that result. If there is an outage, tell the caller the cause and expected fix time instead of troubleshooting.",
  {"pincode":"6-digit pincode from verify_account. Never ask the caller for it."}),
 ("run_line_test","POST","line-test","I'm running a quick check on your connection.",
  "Use this only when check_outage returned outage false but the caller's internet still does not work. Tell the caller the result and the self-fix step.",
  {"mobile":M}),
 ("raise_ticket","POST","tickets","Thank you. I'm raising that support ticket now.",
  "Call this only after you read the ticket summary back and the caller said a clear yes. Use it when the problem is not solved after the outage check, line test and self-fix step, or a verified caller asks for a ticket or technician. Never call it twice for the same problem. Then read the ticket number back slowly.",
  {"mobile":M,"issue":"One of: no_internet, slow_speed, no_signal, billing, other.",
   "priority":"P1, P2 or P3. Use the recommended_priority from run_line_test if there is one, else P3.",
   "summary":"One or two sentences: what the caller said and what was tried. No account digits."}),
]
for n,m,p,pre,d,ps in TOOLS:
    j={"name":n,"description":d,"pre_call_message":pre,
       "parameters":{"type":"object","properties":{k:{"type":"string","description":v} for k,v in ps.items()},"required":list(ps)},
       "key":"custom_task",
       "value":{"method":m,"param":{k:f"%({k})s" for k in ps},"url":B+p,"api_token":"Bearer <MESA_CLASS_KEY>","headers":{"X-Mesa-Soft-Errors":"1"}}}
    (pathlib.Path(__file__).parent/f"{n}.json").write_text(json.dumps(j,indent=2)+"\n")
