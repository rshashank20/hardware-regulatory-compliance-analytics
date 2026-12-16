"""Rebuild the revised synthetic snapshot from the preserved source CSVs. Python is a build utility, not the candidate's analytical method."""
import csv, json, random
from pathlib import Path
from collections import Counter, defaultdict
from datetime import date
ROOT=Path(__file__).resolve().parents[1]
ASOF='2026-12-01'
rng=random.Random(20261216)
def read(name): return list(csv.DictReader((ROOT/'data/source_snapshot'/f'{name}.csv').open(encoding='utf-8')))
def write(path,rows):
    path=ROOT/path; path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def group(rows,key):
    d=defaultdict(list)
    for r in rows:d[r[key]].append(r)
    return d
def cnt(rows,k):return dict(Counter(r[k] for r in rows))
def status(r):
    val=r['concentration_percent']; lim=float(r['regulatory_limit_percent'])
    if val!='' and float(val)>lim:
        return 'Potential Non-Compliance' if r['exemption_status']=='None' else 'Exemption Review Required'
    if val=='' or not r['evidence_reference'] or r['evidence_type']=='None on File':return 'Insufficient Evidence'
    return 'Pass Screening'
limits={r['substance_name']:float(r['regulatory_limit_percent']) for r in read('substance_assessments')}
sup,comp,prod,bom,mat,docs,acts=[read(n) for n in ['supplier_master','component_master','product_master','product_bom','material_master','documentation_tracker','corrective_actions']]
cm={r['component_id']:r for r in comp}
sm={r['supplier_id']:r for r in sup}
# Correct coarse material categorization from the name rather than assigning random unrelated material types.
for m in mat:
    name=m['material_name'].lower()
    if any(x in name for x in ['pvc','housing','pbt','solder mask','compound','bezel','sleeve','paint','film','abs','polycarbonate']):t='Polymer / Coating'
    elif any(x in name for x in ['copper','aluminium','steel','brass','nickel','alloy','contact','shaft','casing']):t='Metal'
    elif any(x in name for x in ['ceramic','ferrite','dielectric']):t='Ceramic'
    elif 'glass' in name:t='Glass'
    else:t='Composite / Other'
    m['material_type']=t
# Scope assumption for all modeled materials: installed hardware materials selected for Annex II triage.
# Battery pack is renamed power module; battery-specific regulation is outside scope.
for c in comp:
    if c['component_category']=='Battery Pack':
        c['component_category']='Power Module'
        c['component_name']=c['component_name'].replace('Battery Pack','Power Module')
for m in mat:
    if m['material_name']=='lithium cell casing':
        m['material_name']='power module metal casing';m['material_type']='Metal'
# Preserve original rows. Replace unsupported N/A with evidence gap; model the previously omitted pairs as explicit
# simulated supplier FMD assessments or explicit evidence gaps (not real testing).
a=read('substance_assessments')
existing={(r['material_id'],r['substance_name']) for r in a}
for r in a:
    r['record_origin']='Original simulated assessment'
    if r['assessment_status']=='Not Applicable':
        r['not_applicable_justification']='Original non-use assumption does not prove scope or concentration; request evidence.'
        r['evidence_reference']='';r['evidence_type']='None on File'
    if r['evidence_reference']:r['evidence_reference']='SIM-'+r['assessment_id']
    if r['exemption_status']=='Verified Applicable Exemption':r['exemption_status']='Claimed - Under Review'
    r['assessment_status']=status(r)
for m in mat:
    c=cm[m['component_id']]
    for substance,lim in limits.items():
        if (m['material_id'],substance) in existing:continue
        aid=f'ASM-{len(a)+1:05d}'; available=rng.random()<.94
        r=dict(assessment_id=aid,material_id=m['material_id'],component_id=m['component_id'],supplier_id=c['supplier_id'],substance_name=substance,
             concentration_percent=round(lim*rng.uniform(.002,.30),5) if available else '',concentration_unit='% by weight (homogeneous material)',
             regulatory_limit_percent=lim,assessment_date=ASOF,evidence_type='Material Declaration (FMD)' if available else 'None on File',
             evidence_reference='SIM-'+aid if available else '',exemption_status='None',not_applicable_justification='',
             assessment_status='',record_origin='Added simulated coverage assessment')
        r['assessment_status']=status(r);a.append(r)
# Future actual closures cannot be closed at cutoff. Keep original snapshot for audit.
future=0
for r in acts:
    if r['actual_closure_date'] and r['actual_closure_date']>ASOF: r['actual_closure_date']='';future+=1
    r['action_status']='Closed' if r['actual_closure_date'] else ('Overdue' if r['target_closure_date']<ASOF else 'Open')
for r in docs:
    r['document_readiness']='Ready' if r['document_status']=='Valid' and r['verification_status']=='Verified' else (
        'Missing' if r['document_status']=='Missing' else 'Review Overdue' if r['document_status']=='Review Overdue' else 'Pending Verification')
prio={'Pass Screening':0,'Insufficient Evidence':1,'Exemption Review Required':2,'Potential Non-Compliance':3}
ar=group(a,'component_id');dr=group(docs,'component_id');acr=group(acts,'component_id');br=group(bom,'component_id');mr=group(a,'material_id')
cs=[]
for c in comp:
    k=c['component_id']; st=max((r['assessment_status'] for r in ar[k]),key=prio.get); exposure=len(set(r['product_id'] for r in br[k]))
    doc_gap=sum(r['document_readiness']!='Ready' for r in dr[k]);open_act=sum(r['action_status']!='Closed' for r in acr[k]);over=sum(r['action_status']=='Overdue' for r in acr[k])
    risk='Critical' if st=='Potential Non-Compliance' and (c['component_criticality']=='High' or exposure>=3) else (
        'High' if st in ('Potential Non-Compliance','Exemption Review Required') or over or (st=='Insufficient Evidence' and c['component_criticality']=='High') else (
        'Medium' if st=='Insufficient Evidence' or doc_gap or open_act else 'Low'))
    ready='Review Required' if st!='Pass Screening' or doc_gap or open_act else 'Screening & Records Ready'
    cs.append(dict(**c,supplier_name=sm[c['supplier_id']]['supplier_name'],country=sm[c['supplier_id']]['country'],
        component_screening_status=st,risk_priority=risk,products_used_in=exposure,document_gaps=doc_gap,open_actions=open_act,overdue_actions=over,
        review_readiness=ready,assessment_pairs=len(ar[k]),insufficient_pairs=sum(r['assessment_status']=='Insufficient Evidence' for r in ar[k])))
cd={r['component_id']:r for r in cs}
ps=[]
for p in prod:
    rows=[cd[r['component_id']] for r in bom if r['product_id']==p['product_id']]
    ps.append(dict(**p,product_review_status=max((r['component_screening_status'] for r in rows),key=prio.get),
        components_in_bom=len(rows),flagged_components=sum(r['component_screening_status']!='Pass Screening' for r in rows),
        components_requiring_review=sum(r['review_readiness']=='Review Required' for r in rows)))
ms=[dict(**m,material_screening_status=max((r['assessment_status'] for r in mr[m['material_id']]),key=prio.get)) for m in mat]
reg=[dict(substance_name=s,regulatory_limit_percent=l,limit_ppm=int(l*10000),unit='% by weight (homogeneous material)',source='https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015L0863') for s,l in limits.items()]
raw=dict(supplier_master=sup,component_master=comp,product_master=prod,product_bom=bom,material_master=mat,substance_assessments=a,documentation_tracker=docs,corrective_actions=acts,regulatory_reference=reg)
processed=dict(component_compliance_summary=cs,product_compliance_summary=ps,material_compliance_summary=ms)
for name,rows in raw.items():write(Path('data/raw')/f'{name}.csv',rows)
for name,rows in processed.items():write(Path('data/processed')/f'{name}.csv',rows)
# Model deliberately imports one component dimension (the summary) and one product dimension (summary).
for name,rows in {**raw,**processed}.items():
    if name in ['component_master','product_master','material_master']:continue
    write(Path('powerbi/data_model')/f'{name}.csv',rows)
metrics=dict(as_of=ASOF,suppliers=len(sup),components=len(comp),products=len(prod),materials=len(mat),assessments=len(a),
    source_assessments=len(existing),added_assessments=len(a)-len(existing),documents=len(docs),actions=len(acts),
    assessment_status=cnt(a,'assessment_status'),component_status=cnt(cs,'component_screening_status'),risk=cnt(cs,'risk_priority'),
    document_status=cnt(docs,'document_readiness'),action_status=cnt(acts,'action_status'),
    products_requiring_review=sum(r['components_requiring_review']>0 for r in ps),closed_after_cutoff=future,
    components_requiring_review=sum(r['review_readiness']=='Review Required' for r in cs),
    flagged_no_action=sum(r['component_screening_status']!='Pass Screening' and not acr[r['component_id']] for r in cs),
    shared_components=sum(r['products_used_in']>=2 for r in cs))
(ROOT/'data/metrics.json').write_text(json.dumps(metrics,indent=2))
(ROOT/'data/dashboard_data.json').write_text(json.dumps(dict(metrics=metrics,components=cs,products=ps,bom=bom,assessments=a,documents=docs,actions=acts,suppliers=sup,materials=ms,regulatory=reg),separators=(',',':')))
print(json.dumps(metrics,indent=2))
