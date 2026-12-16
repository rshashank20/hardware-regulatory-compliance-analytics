import csv,json
from collections import Counter,defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name,processed=False):return list(csv.DictReader((ROOT/'data'/('processed' if processed else 'raw')/f'{name}.csv').open()))
A=read('substance_assessments');C=read('component_compliance_summary',True);M=read('material_master');B=read('product_bom');P=read('product_compliance_summary',True);S=read('supplier_master');D=read('documentation_tracker');X=read('corrective_actions')
checks=[]
def ck(name,condition):
    checks.append((name,bool(condition)));assert condition,name
ck('Unique assessment IDs',len({r['assessment_id'] for r in A})==3000)
ck('Full 300 × 10 pair coverage',len({(r['material_id'],r['substance_name']) for r in A})==3000 and all(n==10 for n in Counter(r['material_id'] for r in A).values()))
ck('All materials resolve',set(r['material_id'] for r in A)==set(r['material_id'] for r in M))
ck('Correct RoHS limits',all(float(r['regulatory_limit_percent'])==(.01 if r['substance_name']=='Cadmium (Cd)' else .1) for r in A))
ck('Assessment refers to authoritative component and supplier',all({m['material_id']:m['component_id'] for m in M}[a['material_id']]==a['component_id'] and {c['component_id']:c['supplier_id'] for c in C}[a['component_id']]==a['supplier_id'] for a in A))
def status(r):
    f=r['concentration_percent'];l=float(r['regulatory_limit_percent'])
    if f!='' and float(f)>l:return 'Potential Non-Compliance' if r['exemption_status']=='None' else 'Exemption Review Required'
    if f=='' or not r['evidence_reference'] or r['evidence_type']=='None on File':return 'Insufficient Evidence'
    return 'Pass Screening'
ck('Every screening status re-derived',all(status(r)==r['assessment_status'] for r in A))
ck('Zero evidence gaps pass',all(r['concentration_percent']!='' and r['evidence_reference'] and r['evidence_type']!='None on File' for r in A if r['assessment_status']=='Pass Screening'))
ck('Numeric zero and equality pass',status(dict(A[0],concentration_percent='0',evidence_reference='test',evidence_type='Supplier Declaration',exemption_status='None'))=='Pass Screening' and status(dict(A[0],concentration_percent=A[0]['regulatory_limit_percent'],evidence_reference='test',evidence_type='Supplier Declaration',exemption_status='None'))=='Pass Screening')
ck('Above limit cannot pass',all(r['assessment_status']!='Pass Screening' for r in A if r['concentration_percent']!='' and float(r['concentration_percent'])>float(r['regulatory_limit_percent'])))
pr={'Pass Screening':0,'Insufficient Evidence':1,'Exemption Review Required':2,'Potential Non-Compliance':3}
ck('Component rollup recomputed',all(c['component_screening_status']==max((r['assessment_status'] for r in A if r['component_id']==c['component_id']),key=pr.get) for c in C))
ck('BOM unique and all foreign keys resolve',len(set((r['product_id'],r['component_id']) for r in B))==len(B) and set(r['component_id'] for r in B)<=set(r['component_id'] for r in C) and set(r['product_id'] for r in B)<=set(r['product_id'] for r in P))
ck('All supplier keys resolve',set(r['supplier_id'] for r in C)<=set(r['supplier_id'] for r in S))
ck('Document counts by component',all(n==2 for n in Counter(r['component_id'] for r in D).values()) and len(D)==300)
ck('Document readiness checks both currency and verification', all((r['document_readiness']=='Ready')==(r['document_status']=='Valid' and r['verification_status']=='Verified') for r in D))
ck('No future actual action closures',all(not r['actual_closure_date'] or r['assigned_date']<=r['actual_closure_date']<='2026-12-01' for r in X))
ck('Action status independently derived',all(r['action_status']==('Closed' if r['actual_closure_date'] else 'Overdue' if r['target_closure_date']<'2026-12-01' else 'Open') for r in X))
ck('Component readiness re-derived',all((c['review_readiness']=='Review Required')==(c['component_screening_status']!='Pass Screening' or any(r['component_id']==c['component_id'] and r['document_readiness']!='Ready' for r in D) or any(r['component_id']==c['component_id'] and r['action_status']!='Closed' for r in X)) for c in C))
cm={r['component_id']:r for r in C}
ck('Product exposure recomputed',all(int(p['components_requiring_review'])==sum(cm[b['component_id']]['review_readiness']=='Review Required' for b in B if b['product_id']==p['product_id']) for p in P))
ck('Assessment counts reconcile',Counter(r['assessment_status'] for r in A)=={'Pass Screening':2733,'Insufficient Evidence':223,'Potential Non-Compliance':30,'Exemption Review Required':14})
ck('Component counts reconcile',Counter(r['component_screening_status'] for r in C)=={'Pass Screening':30,'Insufficient Evidence':90,'Potential Non-Compliance':24,'Exemption Review Required':6})
ck('Document/action counts reconcile',Counter(r['document_readiness'] for r in D)=={'Ready':220,'Missing':20,'Review Overdue':30,'Pending Verification':30} and Counter(r['action_status'] for r in X)=={'Closed':15,'Open':18,'Overdue':38})
ck('All product exposure and review counts reconcile',sum(int(r['components_requiring_review'])>0 for r in P)==8 and sum(r['review_readiness']=='Review Required' for r in C)==134)
for n,p in checks:print(('PASS' if p else 'FAIL'),n)
(ROOT/'data/qa_results.json').write_text(json.dumps([{'check':n,'pass':p} for n,p in checks],indent=2))
print(f'{len(checks)}/{len(checks)} checks passed')
