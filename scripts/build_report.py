from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
ROOT=Path(__file__).resolve().parents[1];O=ROOT/'documentation'
W,H=A4; navy=colors.HexColor('#233B50');blue=colors.HexColor('#336B87');gray=colors.HexColor('#647587'); pale=colors.HexColor('#E9F0F5');red=colors.HexColor('#B84345');amber=colors.HexColor('#B27A29');green=colors.HexColor('#18806B');purple=colors.HexColor('#8065A8')
def head(c,title,sub,p):
 c.setFillColor(navy);c.rect(0,H-100,W,100,fill=1,stroke=0);c.setFillColor(colors.white);c.setFont('Helvetica-Bold',19);c.drawString(38,H-43,title);c.setFont('Helvetica',9.5);c.drawString(38,H-65,sub)
 c.setFillColor(gray);c.setFont('Helvetica',8);c.drawString(38,25,'Synthetic portfolio case | Internal screening, not regulatory certification');c.drawRightString(W-38,25,str(p))
def para(c,text,x,y,width=520,size=10.5,font='Helvetica',color=navy,lead=14):
 c.setFillColor(color);c.setFont(font,size)
 for line in simpleSplit(text,font,size,width):c.drawString(x,y,line);y-=lead
 return y
def section(c,title,y):c.setFillColor(navy);c.setFont('Helvetica-Bold',13);c.drawString(38,y,title);return y-20
def card(c,x,y,w,h,label,val,note,color):
 c.setFillColor(pale);c.roundRect(x,y,w,h,6,fill=1,stroke=0);c.setFillColor(color);c.rect(x,y+h-4,w,4,fill=1,stroke=0);c.setFont('Helvetica-Bold',24);c.drawString(x+12,y+h-28,val);c.setFillColor(navy);c.setFont('Helvetica-Bold',9);c.drawString(x+12,y+19,label);c.setFont('Helvetica',8);c.setFillColor(gray);c.drawString(x+12,y+7,note)
def bar(c,y,label,n,maxn,color, x=38):
 c.setFillColor(navy);c.setFont('Helvetica',10);c.drawString(x,y,label)
 c.setFillColor(pale);c.roundRect(x+207,y-1,205,13,3,fill=1,stroke=0)
 c.setFillColor(color);c.roundRect(x+207,y-1,max(2,205*n/maxn),13,3,fill=1,stroke=0)
 c.setFillColor(navy);c.setFont('Helvetica-Bold',10);c.drawRightString(W-39,y,str(n))
c=canvas.Canvas(str(O/'Management_Compliance_Report.pdf'),pagesize=A4)
head(c,'Hardware compliance review','Management report | Snapshot: 1 December 2026',1)
y=H-125
y=para(c,'Executive finding: 134 of 150 components require further review. Eight finished products contain at least one review-required component; the assessment is a simulated internal triage exercise, not a release decision.',38,y,size=12.5,font='Helvetica-Bold',lead=17)
card(c,38,y-77,168,67,'Components screened','150','25 fictional suppliers',blue);card(c,214,y-77,168,67,'Substance-screen pass','30','20.0% of components',green);card(c,390,y-77,168,67,'Components need review','134','Screen, record or action gap',amber)
y-=105;y=section(c,'Component screening status',y)
for label,n,color in [('Pass Screening',30,green),('Insufficient Evidence',90,amber),('Potential Non-Compliance',24,red),('Exemption Review Required',6,purple)]:
 bar(c,y,label,n,90,color);y-=30
y-=8;y=section(c,'Why the two pass rates differ',y)
y=para(c,'2,733 of 3,000 material-substance pairs pass (91.1%), but every modeled component has 20 pairs. A single unresolved pair is enough to prevent a component screen pass. The worst pair sets the component status; concentrations are never averaged across materials.',38,y)
y-=16;y=section(c,'Document and corrective-action readiness',y)
for label,n,maxn,color in [('Ready documents (of 300)',220,300,green),('Document gaps (of 300)',80,300,amber),('Closed actions (of 71)',15,71,green),('Overdue actions (of 71)',38,71,red)]:
 bar(c,y,label,n,maxn,color);y-=27
c.showPage()
head(c,'Decisions and next actions','Recommended review priorities | Simulated business scenario',2)
y=H-130;y=section(c,'Priority 1: investigate above-limit cases',y)
y=para(c,'44 material-substance records exceed modeled Annex II limits, including 14 with exemption claims requiring manual review. Regulatory Compliance and Engineering should confirm evidence, exact exemption scope and expiry, and alternative components where necessary.',38,y)
y-=20;y=section(c,'Priority 2: resolve evidence and documentation gaps',y)
y=para(c,'223 pairs lack sufficient evidence. Procurement should obtain material composition or appropriate declaration/test documentation. Only 220 of 300 required document records are current and verified; 80 need attention (20 missing, 30 review overdue, 30 pending verification).',38,y)
y-=20;y=section(c,'Priority 3: review corrective-action coverage',y)
y=para(c,'56 actions are still open, including 38 overdue. An additional 49 screening-flagged components have no recorded action. Supplier Quality should assign accountable owners and deadlines, and Compliance should reassess the component after evidence is updated.',38,y)
y-=20;y=section(c,'Method and scope',y)
y=para(c,'The model lists all ten RoHS Annex II substances for each of 300 illustrative homogeneous materials, with 150 components and 8 products. General maximum concentration values are 0.1% by weight, except cadmium at 0.01%. Above-limit claims require review, absent evidence remains insufficient, and component status follows the worst recorded assessment.',38,y)
y-=10;y=para(c,'The revised simulation extends the original dataset by 1,180 material-substance rows. The new concentrations and evidence references are fictional. Seven originally recorded future closures are treated as open at the reporting cutoff. The original input snapshot is retained for traceability.',38,y)
y-=20;y=section(c,'Limitations and sources',y)
y=para(c,'This is a learning case, not actual supplier evidence, testing, certification or legal conformity. Modeled materials are illustrative; real products require expert scope and exemption review, complete technical documentation and authorization.',38,y)
y-=10;y=para(c,'EU RoHS Directive 2011/65/EU and Delegated Directive (EU) 2015/863, Annex II. EUR-Lex: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015L0863. IEC 63000 (technical documentation) and IEC 62321 (test methods).',38,y,size=9.5,lead=13)
c.save()
# Original scenario SOP and checklist PDFs, one page each. Markdown versions are editable.
c=canvas.Canvas(str(O/'Compliance_Assessment_SOP.pdf'),pagesize=A4);head(c,'RoHS screening SOP','Internal procedure | Original simulated example',1);y=H-128
steps=[
('1. Confirm scope','Compliance and Engineering: verify target market, product category, current applicable limits and exemption provisions.'),
('2. Confirm BOM and homogeneous materials','Engineering: link component revision, supplier and all modeled materials to the product BOM.'),
('3. Collect and verify evidence','Procurement and Supplier Quality: request declarations and appropriate composition/test records; verify references and dates.'),
('4. Screen material-substance pairs','Analyst: compare concentration by homogeneous-material weight against Annex II limits; never pass absent evidence. Flag above-limit claims for manual review.'),
('5. Assess exemptions','Authorized Compliance: check exact application, product category, scope and expiry. Do not approve automatically.'),
('6. Roll up and prioritize','Compliance Analyst: assign worst-status component screen and BOM exposure; separate screening from operational priority.'),
('7. Manage corrective actions','Quality: appoint an owner and target date; request evidence or alternative parts as appropriate. Verify closure proof.'),
('8. Authorize review outcome','Authorized Compliance and Engineering: review full technical documentation. Final release authorization is outside this project.')]
for title,desc in steps:
 y=section(c,title,y);y=para(c,desc,38,y,lead=13);y-=14
para(c,'Internal document-review policy: 24 months. This is a simulation policy, not a statutory RoHS expiry. Trigger review on material, supplier, design or regulatory changes.',38,y,size=9,color=gray,lead=12);c.save()
c=canvas.Canvas(str(O/'Audit_Readiness_Checklist.pdf'),pagesize=A4);head(c,'Audit-readiness checklist','Original internal sample | Not a certification audit',1);y=H-126
y=para(c,'Product / revision: __________________________  Reviewed by: __________________________',38,y,size=10)
y=para(c,'Review date: __________________  Mark each item Ready, Gap or N/A (justify N/A).',38,y,size=10);y-=18
items=['Confirm product category, target market and legal scope.','Validate the current BOM and supplier/component revision mapping.','Identify all homogeneous materials in scope.','Account for all ten modeled substance pairs per material.','Check concentration units and applicable Annex II limits.','Obtain current, verified supplier declarations.','Verify material declarations or other suitable supporting evidence.','Investigate each above-limit assessment and identify owners.','Verify exact exemption provision, scope and expiry if claimed.','Review corrective-action deadlines and closure evidence.','Maintain material and evidence revision/retention records.','Document final authorized compliance review decision separately.']
for i,t in enumerate(items,1):
 c.setFillColor(navy);c.setFont('Helvetica',10);c.drawString(38,y,str(i)+'.');y=para(c,t,58,y,width=390,size=10,lead=13);c.setStrokeColor(gray);c.rect(483,y+12,9,9,fill=0);c.line(507,y+12,W-38,y+12);y-=22
y-=5;y=section(c,'Escalation notes and follow-up owner',y)
for _ in range(3):
 c.setStrokeColor(colors.HexColor('#CCD6DF'));c.line(38,y,W-38,y);y-=24
c.save()
