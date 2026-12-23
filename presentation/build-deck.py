"""Builds the pitch deck. Numbers come from business/results.json. Edit LIVE after testing, then rerun."""
import json,pathlib
from pptx import Presentation
from pptx.util import Inches as I,Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S,MSO_CONNECTOR as K
from pptx.enum.text import PP_ALIGN as A,MSO_ANCHOR as M
H=pathlib.Path(__file__).parent;R=json.load(open(H.parent/"business/results.json"));b=R["base"]
LIVE=dict(link="[Add Bolna web-call link]",rec="[Add 60-second recording link]",run="Not run yet",passed="Not run yet",median="Not measured",worst="Not measured",fixed="[Add one failure you found and fixed]")
RED,INK,GR,LT,W=C(0xD7,0x1E,0x28),C(0x26,0x2A,0x30),C(0x62,0x68,0x70),C(0xF4,0xF4,0xF5),C(255,255,255)
P=Presentation();P.slide_width,P.slide_height=I(13.333),I(7.5);n=0
def tx(s,x,y,w,h,t,z=16,c=INK,bold=False,al=A.LEFT,an=M.TOP):
    f=s.shapes.add_textbox(I(x),I(y),I(w),I(h)).text_frame;f.word_wrap=True;f.vertical_anchor=an
    f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
    for i,l in enumerate(t if isinstance(t,list) else [t]):
        p=f.paragraphs[0] if i==0 else f.add_paragraph();p.alignment=al;p.space_after=Pt(6)
        r=p.add_run();r.text=l;r.font.size=Pt(z);r.font.color.rgb=c;r.font.bold=bold;r.font.name="Calibri"
def bx(s,x,y,w,h,t="",fill=LT,c=INK,z=14,bold=False,shape=S.RECTANGLE,line=None):
    q=s.shapes.add_shape(shape,I(x),I(y),I(w),I(h));q.fill.solid();q.fill.fore_color.rgb=fill;q.shadow.inherit=False
    if line: q.line.color.rgb=line
    else: q.line.fill.background()
    f=q.text_frame;f.word_wrap=True;f.vertical_anchor=M.MIDDLE;f.margin_left=f.margin_right=I(.1);f.margin_top=f.margin_bottom=I(.04)
    for i,l in enumerate(t.split("\n")):
        p=f.paragraphs[0] if i==0 else f.add_paragraph();p.alignment=A.CENTER;r=p.add_run();r.text=l;r.font.size=Pt(z);r.font.bold=bold;r.font.color.rgb=c;r.font.name="Calibri"
    return q
def ar(s,x1,y1,x2,y2):
    q=s.shapes.add_connector(K.STRAIGHT,I(x1),I(y1),I(x2),I(y2));q.line.color.rgb=GR;q.line.width=Pt(1.5)
    from lxml import etree
    ln=q.line._get_or_add_ln();e=etree.SubElement(ln,"{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd");e.set("type","triangle")
def sl(title,notes,src=""):
    global n;n+=1;s=P.slides.add_slide(P.slide_layouts[5]);t=s.shapes.title
    t.left,t.top,t.width,t.height=I(.7),I(.5),I(11.9),I(1.05);t.text_frame.text=title;t.text_frame.word_wrap=True;t.text_frame.vertical_anchor=M.TOP
    t.text_frame.margin_left=0;p=t.text_frame.paragraphs[0];p.alignment=A.LEFT;r=p.runs[0].font;r.size=Pt(30);r.bold=True;r.color.rgb=INK;r.name="Calibri"
    if src: tx(s,.7,6.72,11.2,.5,src,10.5,GR)
    tx(s,12.1,6.95,.6,.3,str(n),11,GR,al=A.RIGHT);s.notes_slide.notes_text_frame.text=notes;return s
def tb(s,x,y,w,rows,cw,z=14,rh=.45):
    g=s.shapes.add_table(len(rows),len(rows[0]),I(x),I(y),I(w),I(rh*len(rows)));t=g.table
    for i,v in enumerate(cw):t.columns[i].width=I(v)
    for i,r in enumerate(rows):
        t.rows[i].height=I(rh)
        for j,v in enumerate(r):
            q=t.cell(i,j);q.fill.solid();q.fill.fore_color.rgb=INK if i==0 else (LT if i%2 else W);q.vertical_anchor=M.MIDDLE
            q.text_frame.text=str(v);e=q.text_frame.paragraphs[0].runs
            if e:e[0].font.size=Pt(z);e[0].font.name="Calibri";e[0].font.bold=i==0;e[0].font.color.rgb=W if i==0 else INK
lakh=lambda v:f"{'-' if v<0 else ''}Rs {abs(v)/1e5:.1f} lakh"
cr=lambda v:f"{'-' if v<0 else ''}Rs {abs(v)/1e7:.2f} cr"
# 1
s=sl("Airtel Resolve AI","I built Aisha, a voice agent that answers 'my internet is not working' calls. In three minutes I will show that it works, that it is safe, and when it pays. This is a class simulation on mock data.")
s.shapes.title.top=I(2.1);s.shapes.title.text_frame.paragraphs[0].runs[0].font.size=Pt(54)
bx(s,.7,1.75,1.2,.09,fill=RED);tx(s,.7,3.2,11,.6,"Intelligent internet support, one conversation at a time",24,GR)
tx(s,.7,4.6,11,1.2,["Chirag Golechha, Section A","Mesa School of Business, MRS 4, 23 December 2026"],18)
tx(s,.7,6.4,11,.4,"Educational simulation using a mock API and mock data. Not affiliated with or endorsed by Airtel.",12,GR)
# 2
s=sl("Simple faults still use up a human's time on every call","Many no-internet calls have a simple cause: an area outage, used-up data or a loose cable. A person still verifies, checks and logs each one. Airtel does not publish call volumes, so the volume here is my estimate, built from its reported customer base.",
"Homes base: 14.2 million at end FY26, Open magazine. Human cost: estimate within Rs 60-130 per voice contact, caller.digital (a vendor). Contact rate 5%, internet share 40%, eligible 70%: estimates.")
for i,(v,l) in enumerate([("14.2 million","Airtel Homes customers in India (reported)"),(f"{b['eligible_calls']/1e5:.1f} lakh","internet calls a month this agent could handle (estimate)"),("Rs 80","cost of one human-handled call (estimate)")]):
    tx(s,.7+i*4.1,1.9,3.8,.9,v,38,RED,True);tx(s,.7+i*4.1,2.8,3.6,.9,l,16)
tx(s,.7,4.1,5.6,2.3,["Who calls: customers at home, working or studying, who want a fix now","What they want: the internet back, or a time when it will be"],17)
tx(s,7,4.1,5.6,2.3,["Three common simple causes: an area outage, data used up, a loose cable","A person still verifies, checks and logs each call"],17)
# 3
s=sl("The checks are repeatable, so a voice agent can run them on the first call","These calls follow a fixed order of checks, which suits automation. Voice matters because the customer's internet is down, so an app or chatbot may be out of reach. People keep the cases that need judgement.")
tb(s,.7,1.9,11.9,[["What the caller needs","What Aisha does","What stays with a person"],["An answer now","Picks up and starts checking, day or night","Recharge, billing and plan changes"],["Their own language","English, Hindi and Hinglish, switching mid-call","Disputes and distressed callers"],["The right cause","Same order every time: data, outage, line test","Anything the tools cannot explain"],["A clear next step","Fix time, self-fix step or a ticket after a yes","Any caller who asks for a human"]],[3.1,4.9,3.9],16,.72)
tx(s,.7,5.85,11.9,.6,"Why voice: when the internet is down, a phone call may be the only channel that still works.",18,RED,True)
# 4
s=sl("Try it: call Aisha and report a dead connection","Play the 60-second recording, or call live. Use Kiran's test account for the full journey: verify, no outage, line fault, self-fix, ticket after a yes.","Test accounts are mock data from the Mesa case study.")
bx(s,.7,1.9,5.7,1.1,"Live agent: "+LIVE["link"],RED,W,17,True);bx(s,.7,3.2,5.7,1.1,"Recording: "+LIVE["rec"],INK,W,17,True)
tx(s,.7,4.7,5.7,1.8,["Say: \"No internet since morning.\"","Then try switching to Hindi, or ask for a human."],17)
tb(s,6.9,1.9,5.7,[["Mobile","Last 4","What you should hear"],["9100000204","3388","Line fault, self-fix, then a ticket"],["9100000201","4821","Area outage and fix time"],["9100000202","1137","Data used up, human offered"]],[1.6,.9,3.2],15,.68)
# 5
s=sl("Each check can end the call early, and no ticket is raised without a yes","Read left to right. Data used up or an outage stops the flow, so callers are not put through pointless tests. The ticket is the last resort and needs a clear yes. A caller can reach a human at any point.")
x=[.5,2.65,4.8,6.95,9.1,11.25]
for i,t in enumerate(["Verify\nmobile + last 4","Data left?","Area outage?","Line test","Self-fix step\nworked?","Clear yes?\nRaise ticket"]):
    bx(s,x[i],2.0,1.6,1.05,t,RED if i==5 else INK,W,14,True)
    if i:ar(s,x[i-1]+1.6,2.52,x[i],2.52)
for i,t in enumerate(["Fails twice:\noffer a human","None left: say so,\noffer a human","Yes: cause and\nfix time, stop","Line is fine but\nstill down: offer ticket","It worked:\nclose, no ticket","No: respect it,\nno ticket"]):
    bx(s,x[i]-.1,3.75,1.8,1.0,t,LT,INK,12.5);ar(s,x[i]+.8,3.05,x[i]+.8,3.75)
bx(s,.5,5.15,12.35,.6,"At any point: caller asks for a human, or a tool fails twice  >  two-sentence summary  >  Transfer Call",W,RED,16,True,line=RED)
tx(s,.5,6.0,12.3,.7,"Edge cases: a corrected mobile number restarts verification. \"Say the ID again\" repeats the same ID. A failed ticket call is never retried.",15,GR)
# 6
s=sl("Bolna runs the call, and only the Mesa API supplies the facts","Speech becomes text, the model decides, a tool fetches the facts, and speech goes back. I chose a chained pipeline because I can inspect and swap each step. Update the provider names to match what is saved in Bolna.","Preliminary deck: provider names show the planned setup.")
for i,t in enumerate(["Caller\nweb call","Speech to text\nDeepgram / Sarvam","Language model\nGPT-4.1 mini","Text to speech\nIndian English / Hindi","Caller\nhears reply"]):
    bx(s,.6+i*2.5,1.85,2.05,1.0,t,INK if i in(1,2,3) else LT,W if i in(1,2,3) else INK,14,True)
    if i:ar(s,.6+(i-1)*2.5+2.05,2.35,.6+i*2.5,2.35)
ar(s,6.625,2.85,6.625,3.5);bx(s,2.3,3.5,8.65,.75,"Bolna custom functions: verify_account, check_outage, run_line_test, raise_ticket",RED,W,16,True)
ar(s,6.625,4.25,6.625,4.75);bx(s,3.6,4.75,6.05,.65,"Mesa Sandbox API (mock Airtel data)",LT,INK,16,True)
tx(s,.6,5.7,12.1,.9,["In this build: four tools, English and Hindi, Transfer Call for human handoff","Proposed for production: server-side consent check, unique key per ticket request, backup providers"],15)
# 7
s=sl("Proof: the API contract is verified, and live call results go here","Say exactly what was run. The API contract check is real. The live call rows must come from Bolna Call History. Then name one failure you found and how you fixed it.","API check run on 23 December 2026 directly against the Mesa sandbox, not through the voice agent. Details: evals/api-contract-results.md")
tb(s,.7,1.8,7.3,[["Evidence","Result"],["API responses matching the case study","18 of 18"],["Direct API round trip, median and worst","294 ms and 485 ms"],["Test scenarios designed","42, including all 12 official"],["Live voice tests run",LIVE["run"]],["Live voice tests passed",LIVE["passed"]],["First-reply latency, median",LIVE["median"]],["First-reply latency, worst",LIVE["worst"]]],[4.6,2.7],15,.55)
tx(s,8.5,1.8,4.1,.5,"Found and fixed",20,RED,True);tx(s,8.5,2.4,4.1,3.6,[LIVE["fixed"],"Found in review: a second ticket call with a different summary could return a new ID. Aisha is told to repeat the first ID and never call again."],16)
# 8
s=sl(f"In the base case it saves {b['saving_pct']}% a month, but only if containment holds","The base case saves money. The conservative case loses money, and I am showing that on purpose. Containment, meaning calls finished without a human, decides the result. That is why I am asking for a pilot and not a rollout.",
"Everything except the Homes base and Bolna's Rs 3.83 bundled rate (bolna.ai/pricing) is an estimate. Assumptions: business/assumptions.csv")
f=lambda k,g:[g(R[c][k]) for c in("conservative","base","optimistic")]
pb=lambda v:v.capitalize() if isinstance(v,str) else f"{v} months"
tb(s,.7,1.8,7.7,[["Estimate","Conservative","Base","Optimistic"],["Human cost per call"]+f("human_cost_per_call",lambda v:f"Rs {v}"),["AI cost per call"]+f("ai_cost_per_call",lambda v:f"Rs {v:.0f}"),["Containment","35%","50%","65%"],["Monthly saving"]+f("monthly_saving",lakh),["Annualised saving"]+f("annualised_saving",cr),["Payback on one-time cost"]+f("payback_months",pb)],[2.6,1.7,1.7,1.7],15,.62)
tx(s,8.9,1.8,3.8,.9,f"{b['break_even_containment_pct']}%",44,RED,True);tx(s,8.9,2.75,3.8,1.2,"containment needed to break even in the base case (estimate)",16)
tx(s,8.9,4.0,3.8,2.2,["Conservative case: no saving. Longer calls and fewer contained calls cost more than they save.","The pilot replaces these estimates with measured numbers."],16)
# 9
s=sl("Three risks matter most, and each has a control and a stated limit","The controls today are mostly prompt rules, so they guide the model but do not technically force it. In production I would enforce consent and verification on the server.")
tb(s,.7,1.8,11.9,[["Risk","Control in this build","Limit today, and next step"],["Wrong information","Says only what a tool returned. No test answers are in the prompt","Prompt rule. Next: check replies against tool results"],["Action or data without permission","Verify first. Clear yes before a ticket. No OTPs, no bypass for 'admins'","Prompt rule. Next: enforce on the server"],["Tool failure and frustration","Filler line, one retry for checks, no retry for tickets, then a human","No backup provider. Next: add failover"]],[2.7,4.9,4.3],16,1.05)
tx(s,.7,6.2,11.9,.4,"Test plan: 12 official scenarios and 30 more, including prompt injection, fake admins and withdrawn consent.",15,GR)
# 10
s=sl("The ask: approve a four-week pilot with a clear stop rule","I am asking for one decision: approve a four-week pilot on a small share of no-internet calls. If any safety rule breaks, or the targets are missed, we stop.","All thresholds are proposed targets, not results.")
for i,(h,t) in enumerate([("Week 1","Connect systems, test on past cases, measure the baseline"),("Week 2","Small share of calls, with a person supervising"),("Week 3","Widen traffic, fix edge cases, test languages"),("Week 4","Review results and cost, then decide")]):
    bx(s,.7+i*3.02,1.8,2.85,.5,h,RED,W,17,True);bx(s,.7+i*3.02,2.3,2.85,1.15,t,LT,INK,14)
tb(s,.7,3.8,7.6,[["Go only if all are met","Target"],["Contained calls, no repeat call in 7 days","50% or more"],["Cost reduction against the baseline","20% or more"],["First reply, 95th percentile","Under 3 seconds"],["Customer satisfaction","No lower than baseline"]],[5.1,2.5],15,.5)
tx(s,8.8,3.8,3.9,.5,"Stop at once if",20,RED,True);tx(s,8.8,4.35,3.9,2,["Any account detail reaches an unverified caller","Any ticket is raised without a clear yes","Calls then route back to human agents"],16)
P.save(H/"airtel-resolve-ai-pitch.pptx")
