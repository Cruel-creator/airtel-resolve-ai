"""Builds the pitch deck. Numbers come from business/results.json. Edit LIVE after testing, then rerun."""
import json,pathlib
from pptx import Presentation
from pptx.util import Inches as I,Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S,MSO_CONNECTOR as K
from pptx.enum.text import PP_ALIGN as A,MSO_ANCHOR as M
H=pathlib.Path(__file__).parent;R=json.load(open(H.parent/"business/results.json"));b=R["base"]
LIVE=dict(link="[Paste web-call link]",rec="[Paste recording link]",median="1.7 seconds",worst="2.9 seconds",stt="Deepgram Nova-3",llm="GPT-4.1 mini",tts="ElevenLabs Turbo v2.5")
import csv
LOG=[r for r in csv.DictReader(open(H.parent/"evals/test-log.csv")) if r["pass_fail"] in("PASS","FAIL")]
NP=sum(r["pass_fail"]=="PASS" for r in LOG)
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
s=sl("Airtel: AI voice agent for internet support","I built Aisha, a voice agent for calls that say 'my internet is not working'. I will show that it works, that it is safe, and that it pays.")
s.shapes.title.top=I(2.0);s.shapes.title.height=I(1.0);s.shapes.title.text_frame.paragraphs[0].runs[0].font.size=Pt(44)
bx(s,.7,1.7,1.2,.09,fill=RED);tx(s,.7,3.05,11.5,.6,"Meet Aisha. She fixes or routes \"my internet is not working\" calls.",24,GR)
tx(s,.7,4.6,11,1.2,["Chirag Golechha, Section A","Mesa School of Business, 23 December 2026"],18)
tx(s,.7,6.5,11,.4,"Class project on mock data. Not affiliated with Airtel.",12,GR)
# 2
s=sl("\"No internet\" calls cost an estimated ₹1.59 crore a month, and many have a simple cause","Customers call from home, working or studying, and want a fix now. Many of these calls come down to an outage, used-up data or a loose cable. A person still verifies, checks and logs every one. Airtel does not publish call numbers, so volume and cost are my estimates.",
"14.2 million Airtel Homes customers: Open magazine, FY26. Calls = 14.2 million x 5% call monthly x 40% internet x 70% suitable, all estimates. ₹80: estimate within the ₹60-130 range from caller.digital, a vendor.")
for i,(v,l) in enumerate([("1.99 lakh","suitable calls a month (estimate)"),("₹80","cost of one human-handled call (estimate)"),("₹1.59 crore","cost a month today (estimate)")]):
    tx(s,.7+i*4.1,2.0,3.9,.9,v,38,RED,True);tx(s,.7+i*4.1,2.9,3.6,.8,l,16)
tx(s,.7,4.2,5.6,.4,"Who calls",18,INK,True);tx(s,.7,4.7,5.4,1.6,["Customers whose home internet or mobile data has stopped","Often at home, working or studying, and want a fix now"],16)
tx(s,7,4.2,5.6,.4,"Why they call",18,INK,True);tx(s,7,4.7,5.4,1.6,["An outage in the area, data used up, or a loose cable","A person still verifies, checks and logs each call"],16)
# 3
s=sl("Aisha can do the routine checks now, so your team can take the calls that need a person","The checks follow the same order every time, so an agent can run them. And when the internet is down, a phone call may be the one channel that still works.")
tb(s,.7,1.95,11.9,[["Step in the call","Today","With Aisha"],["Verify the caller","A person asks and looks up the account","Asks for the mobile number and last 4 digits, then checks"],["Find the cause","A person checks each system","Checks data, outage and line, in that order"],["Give the next step","A person explains it","Gives the fix time or one self-fix step, in English, Hindi or Hinglish"],["Log a ticket","A person types it","Raises it after a clear yes and reads back the ID"]],[2.6,3.8,5.5],16,.72)
tx(s,.7,5.95,11.9,.6,"Why voice: when the internet is down, a phone call may be the only channel that still works.",18,RED,True)
# 4
s=sl("Live demo: call Aisha and report a dead connection","Play the 60-second recording first, then invite them to call. The test account is mock data from the case study.")
bx(s,.7,1.8,6.6,1.0,"Call the agent: "+LIVE["link"],RED,W,18,True);bx(s,.7,3.0,6.6,1.0,"60-second recording: "+LIVE["rec"],INK,W,18,True)
tx(s,.7,4.35,6.6,.4,"To try it yourself",18,INK,True)
tx(s,.7,4.85,6.6,1.8,["Say: \"No internet since morning.\"","Mobile: 91000 00204. Last 4 digits: 3388","Then say the cable is checked and it is still down"],17)
s.shapes.add_picture(str(H/"chat-test-pass.png"),I(8.5),I(1.45),height=I(4.95))
tx(s,8.2,6.5,3.6,.4,"Real test in Bolna chat, 23 December",12,GR,al=A.CENTER)
# 5
s=sl("Call flow: each check leads to one clear next step","The top row is the happy path. The three boxes below are the edge cases. No ticket is raised without a clear yes.")
x=[.5,2.65,4.8,6.95,9.1,11.25]
for i,t in enumerate(["Verify mobile\nand last 4","Data left?","Outage?","Line test","Self-fix\nstep","Clear yes, then\nticket and ID"]):
    bx(s,x[i],2.35,1.6,1.1,t,RED if i==5 else INK,W,14,True)
    if i:ar(s,x[i-1]+1.6,2.9,x[i],2.9)
tx(s,.5,1.85,6,.4,"Happy path",16,GR,True)
for k,(i,xx,h,t) in enumerate([(1,2.05,"1. Data used up","Say so, give the plan date,\noffer a human. No line test."),(2,5.2,"2. Area outage","Say the cause and fix time.\nNo line test."),(None,9.0,"3. Caller wants a human","At any point: two-line summary,\nthen Transfer Call.")]):
    bx(s,xx,4.6,2.9 if k<2 else 3.85,.5,h,RED,W,15,True);bx(s,xx,5.1,2.9 if k<2 else 3.85,1.0,t,LT,INK,14)
    if i:ar(s,x[i]+.8,3.45,x[i]+.8,4.6)
tx(s,.5,4.1,1.5,.8,"Edge cases",16,GR,True)
# 6
s=sl("Under the hood: Bolna runs the call, and the API supplies the facts","Speech becomes text, the model decides what to do, a tool fetches the facts, and the answer is spoken. Transfer Call is built into Bolna.")
for i,(a,c) in enumerate([("Caller","phone or web"),("Speech to text",LIVE["stt"]),("Language model",LIVE["llm"]),("Text to speech",LIVE["tts"]),("Caller","hears the reply")]):
    bx(s,.6+i*2.5,2.0,2.05,1.1,a+"\n"+c,INK if i in(1,2,3) else LT,W if i in(1,2,3) else INK,14,True)
    if i:ar(s,.6+(i-1)*2.5+2.05,2.55,.6+i*2.5,2.55)
ar(s,6.3,3.1,4.6,3.9);ar(s,6.95,3.1,10.4,3.9)
bx(s,.9,3.9,7.4,.9,"4 tools: verify_account, check_outage,\nrun_line_test, raise_ticket",RED,W,16,True);bx(s,8.9,3.9,3.4,.9,"Handoff: Transfer Call",RED,W,16,True)
ar(s,4.6,4.8,4.6,5.4);ar(s,10.6,4.8,10.6,5.4);bx(s,.9,5.4,7.4,.75,"Mesa Sandbox API (mock Airtel data)",LT,INK,16,True);bx(s,8.9,5.4,3.4,.75,"Human agent",LT,INK,16,True)
# 7
s=sl(f"Proof: {NP} of {len(LOG)} logged tests passed"+("" if len(LOG)>=10 else " so far"),"Say exactly what was tested, including the failures and what was fixed.","Source: evals/test-log.csv, tests run in Bolna on 23 December 2026. Reply time: gap between the caller stopping and Aisha speaking, measured from 2 call recordings (7 replies).")
N={"L01":"Number not in the system","L02":"Valid account, first try","L03":"Same account after tool fix","L04":"Spoken mobile number"}
rows=[["Test","Channel","Result","What we changed"]]
FX={"L01":"Now asks for the number again","L02":"Reconnected tools with the correct key","L03":"","L04":"Stays quiet while digits are spoken"}
for r in LOG[:12]: rows.append([N.get(r["test_id"],r["test_id"]+" "+r["scenario"][:34]),r["channel (chat / web call)"].capitalize(),r["pass_fail"].capitalize(),FX.get(r["test_id"],r["fix"][:44])])
tb(s,.7,1.75,8.3,rows,[3.1,1.0,.9,3.3],13,min(.5,4.8/len(rows)))
for k,(v,l) in enumerate([(LIVE["median"],"reply time, median"),(LIVE["worst"],"reply time, worst")]):
    tx(s,9.5,1.75+k*1.5,3.3,.6,v,26,RED,True);tx(s,9.5,2.35+k*1.5,3.3,.4,l,15)
# 8
bl=b["ai_assisted_monthly"]/b["eligible_calls"]
s=sl(f"Business case: saves an estimated {lakh(b['monthly_saving']).replace('Rs ','₹')} a month if half the calls need no human","Aisha costs about ₹22 a call. Half the calls still reach a person, so the true average is about ₹61 against ₹80 today. If only 35% are handled without a person and calls run longer, it loses money. That is why I am asking for a pilot.",
"All figures are estimates except Bolna's ₹3.83 a minute bundled rate (bolna.ai/pricing). AI call: 3.5 minutes at ₹6.33, including estimated platform and phone charges. Workings: business/airtel-roi-model.xlsx")
tb(s,.7,1.95,7.6,[["Estimate, base case","Human only","With Aisha"],["Cost of one call handled by","₹80 (person)",f"₹{b['ai_cost_per_call']:.0f} (Aisha)"],["Average per call, including handoffs","₹80",f"₹{bl:.0f}"],["Cost a month",cr(b["current_monthly"]).replace("Rs ","₹").replace("cr","crore"),cr(b["ai_assisted_monthly"]).replace("Rs ","₹").replace("cr","crore")]],[3.8,1.8,2.0],16,.75)
tx(s,8.9,1.95,3.8,.8,lakh(b["monthly_saving"]).replace("Rs ","₹"),36,RED,True);tx(s,8.9,2.7,3.8,.5,"saved a month (estimate)",16)
tx(s,8.9,3.5,3.8,.8,f"{b['payback_months']} months",36,RED,True);tx(s,8.9,4.25,3.8,.5,"to pay back (estimate)",16)
tx(s,.7,5.4,11.9,.9,"The catch: in my cautious case (35% need no human, and calls run longer) it loses money. The pilot will show which is real.",17,INK,True)
# 9
s=sl("Risks and guardrails: three risks, and how Aisha is built to prevent each","These are instructions the model follows, checked by testing. They are not technical locks, and I say so if asked.")
tb(s,.7,1.95,11.9,[["Risk","How the agent prevents it"],["She says something untrue","Says only what a tool returned. If she does not know, she says so"],["She acts without permission","Verifies the caller first. Raises a ticket only after a clear yes"],["A tool is slow or fails","Says a waiting line, retries a check once, then offers a human. Never retries a ticket"]],[3.9,8.0],18,.95)
# 10
s=sl("Pilot and ask: approve a four-week pilot on a small share of calls","One decision today: approve the pilot. One number decides what happens next.","Targets are proposals, not results.")
for i,(h,t) in enumerate([("Week 1","Connect and test. Measure today's baseline"),("Week 2","Small share of calls, supervised"),("Week 3","More calls. Fix what fails"),("Week 4","Review the results and decide")]):
    bx(s,.7+i*3.02,1.95,2.85,.5,h,INK,W,17,True);bx(s,.7+i*3.02,2.45,2.85,.95,t,LT,INK,15)
tx(s,.7,3.85,3.6,.4,"The metric",18,RED,True);tx(s,.7,4.35,3.5,1.6,["Calls solved without a human, with no repeat call in 7 days"],17)
tx(s,4.8,3.85,3.8,.4,"Go or no-go",18,RED,True);tx(s,4.8,4.35,3.8,2,["Go: 50% or more","No-go: below 50%, or any ticket raised without a clear yes"],17)
tx(s,9.1,3.85,3.6,.4,"The ask",18,RED,True);tx(s,9.1,4.35,3.5,2,["Approve the pilot","Name one owner from customer support"],17)
P.save(H/"airtel-resolve-ai-pitch.pptx")
