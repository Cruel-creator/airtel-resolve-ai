from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document();s=d.sections[0];s.page_width,s.page_height=Cm(21),Cm(29.7)
s.left_margin=s.right_margin=Cm(1.9);s.top_margin=s.bottom_margin=Cm(1.1)
n=d.styles["Normal"];n.font.name="Calibri";n.font.size=Pt(10);n.paragraph_format.space_after=Pt(2);n.paragraph_format.line_spacing=1.0
for k,z in(("Title",21),("Heading 1",12.5)):
    q=d.styles[k];q.font.name="Calibri";q.font.size=Pt(z);q.font.bold=True;q.font.color.rgb=RGBColor(0xD7,0x1E,0x28) if k!="Title" else RGBColor(0x26,0x2A,0x30)
    q.element.rPr.rFonts.set(qn("w:asciiTheme"),"") if False else None
    for a in("w:asciiTheme","w:hAnsiTheme"):
        if q.element.rPr.rFonts.get(qn(a)):del q.element.rPr.rFonts.attrib[qn(a)]
    q.paragraph_format.space_before=Pt(4 if k!="Title" else 0);q.paragraph_format.space_after=Pt(2)
def tab(rows,w):
    t=d.add_table(len(rows),len(rows[0]));t.style="Table Grid";t.autofit=False
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            c=t.cell(i,j);c.width=Cm(w[j]);p=c.paragraphs[0];p.paragraph_format.space_after=Pt(0);u=p.add_run(v);u.font.size=Pt(10);u.bold=i==0
            if i==0:
                e=OxmlElement("w:shd");e.set(qn("w:val"),"clear");e.set(qn("w:fill"),"EDEDEE");c._tc.get_or_add_tcPr().append(e)
H=lambda t:d.add_heading(t,1);P=d.add_paragraph
d.add_paragraph("Airtel Resolve AI: internet support voice agent",style="Title")
P("Chirag Golechha, Section A. Mesa School of Business, 23 December 2026. Class project on mock data, not affiliated with Airtel.")
H("Problem");P("Many \"my internet is not working\" calls have a simple cause: an area outage, used-up data or a loose cable. A person still verifies, checks and logs each one.")
H("Solution");P("Aisha is an inbound voice agent in English, Hindi and Hinglish. She verifies the caller, finds the cause, gives one clear next step, and raises a ticket only after a clear yes. She hands over to a person when asked, or when she cannot help.")
H("How it works");P("Caller > speech to text (Deepgram Nova-3) > language model (GPT-4.1 mini) > text to speech (ElevenLabs Turbo v2.5), all run by Bolna.")
tab([["Tool","What it does"],["verify_account","Checks mobile number and last 4 digits; returns plan and data left"],["check_outage","Looks for an outage in the caller's area"],["run_line_test","Tests the line and returns one self-fix step"],["raise_ticket","Creates a ticket, only after a clear yes"],["Transfer Call","Bolna's built-in handoff to a person"]],[4,13.2])
H("Guardrails");P("No account details before verification. Facts only from tools. A failed check is retried once, then a person is offered. A ticket is never retried. These are instructions tested by calls, not technical locks.")
H("Results so far")
tab([["Measure","Result"],["Tests in Bolna","4 logged: 1 passed, 3 failed"],["Reply time","1.7 s median, 2.9 s worst (7 replies in 2 call recordings)"],["Cost per AI call","Not measured yet; estimate ₹22"],["Fixed after a failure","Valid account could not be verified; tools reconnected with the correct key; same account then passed"],["Still open","Spoken mobile numbers were misread; prompt changed, retest needed"]],[4,13.2])
H("Business case (estimates)")
tab([["Base case","Human only","With Aisha"],["Average cost per call, including handoffs","₹80","₹61"],["Cost a month, 1.99 lakh calls","₹1.59 crore","₹1.22 crore"]],[8.2,4.5,4.5])

P("Saving: ₹37.4 lakh a month, payback in 1.1 months, if half the calls need no person. In the cautious case, 35% and longer calls, it loses money.")
H("Next step");P("A four-week pilot on a small share of calls. Go if 50% or more are solved without a person and with no repeat call in 7 days. Stop if any ticket is raised without a clear yes.")
H("Links")
G="https://github.com/Cruel-creator/airtel-resolve-ai/blob/main/"
def link(p,text,url):
    rid=p.part.relate_to(url,"http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",is_external=True)
    h=OxmlElement("w:hyperlink");h.set(qn("r:id"),rid);u=p.add_run(text);u.font.color.rgb=RGBColor(0x1A,0x5F,0xB4);u.font.underline=True;h.append(u._r);p._p.append(h)
q=P()
L=[("Call log",G+"submission/call-log.csv"),("Pitch deck","https://docs.google.com/presentation/d/1h-0gGtUWQsP7aSL13aRksr_bUOxsWjwXnD4pQe_M7qM/edit?usp=sharing"),("Prompt",G+"submission/system-prompt.txt"),("Tool JSON","https://github.com/Cruel-creator/airtel-resolve-ai/tree/main/submission/tools"),("42 test scenarios",G+"evals/evaluation-set.csv"),("Architecture",G+"docs/architecture.md"),("GitHub repo","https://github.com/Cruel-creator/airtel-resolve-ai")]
for i,(a,b) in enumerate(L):
    link(q,a,b)
    if i<len(L)-1:q.add_run("  |  ")
f=P();r=f.add_run("Sources: 14.2 million Airtel Homes customers, Open magazine, FY26. Bolna ₹3.83 a minute, bolna.ai/pricing. Human call ₹60-130, caller.digital (vendor). All other inputs are estimates.");r.font.size=Pt(8.5)
d.save("/home/user/airtel-resolve-ai/submission/one-pager.docx")
