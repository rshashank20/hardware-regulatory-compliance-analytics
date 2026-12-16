# Interview study guide — 3 hours of hands-on practice

**Do not memorize this script as if you personally performed laboratory tests.** This is an AI-assisted simulated portfolio project. Open the workbook and dashboard, practice a few inputs and recreate the Power BI report before describing your own work.

## 1. Business understanding (30 min)
RoHS restricts ten hazardous substances in applicable electrical/electronic equipment. The legal limit is measured by weight in each homogeneous material, not averaged across the product. A cable has separate metal conductor and plastic insulation. Lead at 0.12% in one material is above the general 0.1% limit even if the whole cable average is lower. Cadmium has a 0.01% limit, equivalent to 100 ppm.

A declaration or test report is evidence; a missing reference is not proof. An exemption is specific to the application, scope and expiry. The project only flags an exemption for manual review. Product stewardship means considering environmental obligations across design, sourcing, use and retirement.

## 2. Learn the model (45 min)
Supplier -> Component -> Material -> Substance assessment. Product BOM links products and components because one part may be used in many products. Documents and corrective actions belong to components. In the simulation, each component has two illustrative materials × 10 substance rows = 20 pairs. Full data has 150 × 20 = 3,000 pairs.

1. Open Assessment tab. Pick a row with concentration below its limit and evidence on file. Explain IF and VLOOKUP. Change concentration temporarily above the limit; check the component and product status. Restore it.
2. Find a row with no concentration. Explain why blank is insufficient and zero is not blank.
3. Open Documents. Explain current **and** verified = Ready. Find pending verification.
4. Open Actions. Review assigned/target/actual closure fields and overdue status.
5. Open Components. Trace a material gap to worst-status rollup, review readiness and risk priority. Never average percentages.

## 3. Dashboard walkthrough (45 min)
Open the HTML offline dashboard and reset filters. Executive KPIs: 150 components, 30 pass substance screening, 24 potential non-compliance, 134 need review, 8 exposed products. Select a component ID and inspect its 20 pairs, docs and actions. Filter a supplier and then a product. Page 2: 3,000 pairs, 2,733 pass, 44 above-limit (30 + 14 exemption cases), 223 insufficient. Select cadmium (300 pairs). Page 3: 220 verified/current of 300 documents = 73.3%; 80 gaps; 38 overdue of 71 total actions; 15 closed = 21.1%.

## 4. Power BI practice (40–60 min)
Use powerbi/README.md to import the nine CSVs, connect the eight relationships and create the listed measures. Focus on understanding distinct component counts vs BOM usages. Create the first page independently. Save the .pbix and confirm the baseline. Do not claim a native Power BI dashboard until you have done this.

## 5. Interview answers (20 min)

### 30-second introduction
"I worked on a simulated hardware environmental-compliance case. It models 150 components from 25 suppliers and 3,000 material-substance pairs. I use RoHS thresholds at the homogeneous-material level to flag exceedances and missing evidence, then roll issues up to affected products. The review queue also considers document verification and corrective actions. It supports internal decision-making, not formal certification."

### 90-second structure
- Problem: scattered supplier/material evidence and shared components make product-level release reviews difficult.
- Approach: connected BOM, material, substance, document and action tables; VLOOKUP for limits, IF for screening, COUNTIFS for aggregation; distinct IDs for component KPIs.
- Result: 30 component passes, 120 screening-flagged; 134 require review including missing documents/open actions; 8 affected products; 38 overdue actions.
- Recommendations: request evidence, investigate above-limit material, validate exemptions, prioritize high-criticality and shared components, assign overdue actions.
- Limitations: fictional data, two illustrative materials per component, no actual tests or conformity determination. AI assisted the project; explain the steps you personally reviewed and reproduced.

### Common follow-ups
1. **Why 20% pass when 91.1% of pairs pass?** Every component has 20 pairs; a single unresolved pair prevents a component screen pass.
2. **What is 0.1% in ppm?** 1,000 ppm. Cadmium 0.01% = 100 ppm.
3. **What if lead concentration is 0.1% exactly?** It is at the maximum; in the model it passes only with evidence and no other gap.
4. **What if a supplier says lead isn't used?** Obtain credible declaration evidence; non-use assumptions alone are insufficient.
5. **What if exemption is claimed?** Screen flags manual review, verify actual exemption text, application and expiry.
6. **Why 134 review required but 120 flagged?** Some components pass the substance screen but have incomplete documents or open actions.
7. **Does a closed CAPA mean compliant?** No. Updated valid evidence and reassessment are required.
8. **What is IEC 63000?** Technical documentation for assessing EEE against substance restrictions. IEC 62321 series addresses determination/test methods.
9. **What is the BOM?** Product-to-component relationship; don't double-count shared parts when counting components.
10. **Why was original data revised?** 1,180 pairs were absent. Explicit new synthetic assessments were added; unsupported non-use was treated as insufficient; seven future closures were not counted as closed.
11. **Are the results from IBM or Spectrum?** No. All data and document references are fictional. SOP is original sample work.
12. **How would you work with engineering and procurement?** Engineering validates BOM/materials and alternate components; procurement requests declarations; quality manages actions; authorized compliance reviews scope/exemptions.
13. **Why use Excel/Power BI rather than ML?** Transparent rules and reporting are appropriate: traceable results, no prediction needed.
14. **What is a document readiness rate?** Current and verified docs / required docs, 220 / 300 = 73.3%.
15. **How did you compute a risk band?** Critical when above-limit non-exempt component is high criticality or used by at least three products. High covers other exceedances/claims, overdue actions or high-criticality evidence gaps. Medium is remaining gaps. Low has none.
16. **How does a product slicer filter components?** The BOM joins product IDs to component IDs. The Power BI model uses a carefully limited bidirectional edge from component to BOM, avoiding ambiguous loops.
17. **What isn't covered?** Real lab testing, actual legal conformity, detailed legal exemptions, other environmental legislation, real company data.
18. **Example scenario: 0.012% Cd with evidence?** Exceedance; flag investigation or exemption review if a claim exists.
19. **The most important action?** Investigate above-limit cases first, then secure missing evidence and track corrective actions with deadlines.
20. **What would you improve?** Add material revision and evidence authenticity checks; replace synthetic inputs with verified documents; review actual regulatory scope under expert supervision.

## One-page revision
RoHS | 10 substances | 0.1% except Cd 0.01% | homogeneous material | evidence + limit | no automatic exemption approval | worst-status rollup | 150 components, 300 materials, 3,000 pairs | 30 pass, 24 exceedance, 6 exemption, 90 evidence | 134 review | 8 products | 220/300 docs | 38 overdue | simulated, not certification.
