# DAX measures — paste individually

Use component_compliance_summary as the main component dimension. No measure relies on an inactive relationship. Counts use the existing row grain.

```dax
Total Components = DISTINCTCOUNT(component_compliance_summary[component_id])
```
```dax
Passing Components = CALCULATE([Total Components], KEEPFILTERS(component_compliance_summary[component_screening_status] = "Pass Screening"))
```
```dax
Potentially Non-Compliant = CALCULATE([Total Components], KEEPFILTERS(component_compliance_summary[component_screening_status] = "Potential Non-Compliance"))
```
```dax
Review Required = CALCULATE([Total Components], KEEPFILTERS(component_compliance_summary[review_readiness] = "Review Required"))
```
```dax
Products Exposed = CALCULATE(DISTINCTCOUNT(product_bom[product_id]), KEEPFILTERS(component_compliance_summary[review_readiness] = "Review Required"))
```
```dax
Review-Required BOM Usages = CALCULATE(COUNTROWS(product_bom), KEEPFILTERS(component_compliance_summary[review_readiness] = "Review Required"))
```
```dax
Assessment Pairs = COUNTROWS(substance_assessments)
```
```dax
Passing Assessments = CALCULATE([Assessment Pairs], KEEPFILTERS(substance_assessments[assessment_status] = "Pass Screening"))
```
```dax
Exceedance Cases = CALCULATE([Assessment Pairs], KEEPFILTERS(substance_assessments[assessment_status] IN {"Potential Non-Compliance", "Exemption Review Required"}))
```
```dax
Evidence Gaps = CALCULATE([Assessment Pairs], KEEPFILTERS(substance_assessments[assessment_status] = "Insufficient Evidence"))
```
```dax
Exemption Cases = CALCULATE([Assessment Pairs], KEEPFILTERS(substance_assessments[assessment_status] = "Exemption Review Required"))
```
```dax
Required Documents = COUNTROWS(documentation_tracker)
```
```dax
Ready Documents = CALCULATE([Required Documents], KEEPFILTERS(documentation_tracker[document_readiness] = "Ready"))
```
```dax
Document Gaps = [Required Documents] - [Ready Documents]
```
```dax
Document Readiness Rate = DIVIDE([Ready Documents], [Required Documents])
```
```dax
Total Actions = COUNTROWS(corrective_actions)
```
```dax
Closed Actions = CALCULATE([Total Actions], KEEPFILTERS(corrective_actions[action_status] = "Closed"))
```
```dax
Open Actions = CALCULATE([Total Actions], KEEPFILTERS(corrective_actions[action_status] <> "Closed"))
```
```dax
Overdue Actions = CALCULATE([Total Actions], KEEPFILTERS(corrective_actions[action_status] = "Overdue"))
```
```dax
Action Closure Rate = DIVIDE([Closed Actions], [Total Actions])
```

Unfiltered control values: 150 total components, 30 passing, 24 potential non-compliance, 134 requiring review, 8 exposed products, 3,000 assessment pairs, 2,733 passing, 44 above-limit cases, 223 evidence gaps, 14 exemption cases, 300 required docs, 220 ready (73.3%), 80 gaps, 71 total actions, 15 closed (21.1%), 56 open including 38 overdue.
