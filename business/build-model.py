"""Editable model: change the inputs, the formulas recalculate."""
import csv,pathlib
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
H=pathlib.Path(__file__).parent;w=Workbook();s=w.active;s.title="Model"
r=list(csv.reader(open(H/"assumptions.csv")));s.append(["Input","Unit","Conservative","Base","Optimistic","Basis"]);pos={}
for i,x in enumerate(r[1:],2): s.append([x[0],x[1]]+[float(v) for v in x[2:5]]+[x[5]]);pos[x[0]]=i
s.append([]);s.append(["Result","Unit"]);k=s.max_row
F=[("eligible_calls","calls","={homes_customers}*{monthly_contact_rate}*{internet_issue_share}*{eligibility_rate}"),("ai_cost_per_call","INR","={ai_minutes_per_call}*({ai_bundle_per_min}+{platform_fee_per_min}+{telephony_per_min})"),("current_monthly_cost","INR","={eligible_calls}*{human_cost_per_call}"),("ai_assisted_monthly_cost","INR","={eligible_calls}*{ai_cost_per_call}+{eligible_calls}*(1-{containment_rate})*{human_cost_per_call}*{escalated_human_cost_factor}+{fixed_monthly_cost}"),("monthly_saving","INR","={current_monthly_cost}-{ai_assisted_monthly_cost}"),("saving_share","share","={monthly_saving}/{current_monthly_cost}"),("annualised_saving","INR","={monthly_saving}*12"),("payback_months","months",'=IF({monthly_saving}>0,{one_time_cost}/{monthly_saving},"not achieved")'),("cost_per_contained_call","INR","={ai_assisted_monthly_cost}/({eligible_calls}*{containment_rate})")]
for i,(n,_,_) in enumerate(F):pos[n]=k+1+i
for n,u,f in F:s.append([n,u]+[f.format(**{a:f"{c}{b}" for a,b in pos.items()}) for c in "CDE"])
for c in (1,k):
    for q in s[c]:q.font=Font(bold=True,color="FFFFFF");q.fill=PatternFill("solid",fgColor="262A30")
for i in range(2,s.max_row+1):
    for c in "CDE":
        q=s[f"{c}{i}"];n=s[f"A{i}"].value or "";q.number_format="0%" if s[f"B{i}"].value=="share" else ("0.0" if "months" in n else ("0.00" if "min" in n or "per_call" in n or "contained" in n else "#,##0"))
        if i<k-1:q.font=Font(color="0000FF")
for c,v in zip("ABCDEF",(30,10,16,16,16,100)):s.column_dimensions[c].width=v
s.freeze_panes="C2";w.save(H/"airtel-roi-model.xlsx")
