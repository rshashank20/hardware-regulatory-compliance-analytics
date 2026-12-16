# Revision QA and change log

## What improved from the source version

| Original issue | Revised approach |
|---|---|
| 1,820 pair records; 1,180 of 3,000 possible modeled material–substance combinations not represented | Added explicit synthetic records for missing combinations; most have newly simulated low values and evidence references, some intentionally have gaps. Original raw CSVs retained in data/source_snapshot. |
| 32 non-use assumptions marked Not Applicable | Reclassified as insufficient evidence. Non-use alone is not an applicability determination. |
| 7 actions marked closed despite actual closure after snapshot | Actual closures after cutoff treated as not yet concluded. 15 closed instead of 22. |
| 250 documents marked valid, including 30 with pending verification | Ready requires current AND verified: 220/300 (73.3%). |
| Complex risk scoring | Four explainable priority bands with explicit criteria. Screening, risk, and readiness are distinct. |
| Multiple active relationship paths proposed in Power BI | Single component dimension, single product dimension and eight explicit relationships; no redundant direct supplier fact joins. |
| Static dashboard only | Self-contained HTML dashboard with 3 views, live filters, drill-down, search and visible-record CSV export. |
| Absolute-path build scripts | Portable relative project paths and seeded revision script. |

## Validation completed

- Independent Python QA: 22/22 data integrity, regulatory limit, status, coverage, foreign-key, date, document readiness and rollup checks pass.
- Official EU Annex II general concentration limits verified against Directive (EU) 2015/863 on EUR-Lex.
- Cross-checked calculated workbook cached values against every revised assessment, component screening/readiness/priority, document and action status and product exposure. No mismatches; no cached Excel errors.
- Tested a disposable workbook copy: a passing concentration increased above the applicable limit lowered passing components from 30 to 29; clearing the input produced insufficient evidence; numeric zero passed with complete evidence; restoring returned the count to 30.
- Workbook rendered and inspected; 10 tabs, live formulas, tables, one linked chart and conditional formatting. PDFs rendered and visually checked.
- Dashboard JavaScript executed using a minimal DOM stub. Baseline values, supplier/product/substance filters, search and drilldown markup passed. Browser binary was unavailable, so actual browser rendering and CSV download behavior were not independently exercised in this environment.

## Remaining limitations

- No native Power BI Desktop .pbix file. The Power BI CSV model, relationship guide, DAX, theme and page specs are supplied but have not been executed in native Power BI. Build and confirm them on Windows Power BI Desktop before claiming a Power BI report on the resume.
- Excel uses formula-based summaries and a chart, not native PivotTables. The workbook is scoped to the fixed supplied rows; if adding additional material records or components, extend formula coverage and validate unique pairs.
- The workbook, HTML and Power BI import files share the same baseline snapshot, but are not automatically synchronized. Excel input changes do not update exported dashboard HTML or CSVs.
- No actual laboratory data, physical product teardown, confidential Spectrum artifact or legal conformity decision. All evidence IDs and figures are simulated. The authoritative law, applicability and exemptions must be reviewed for a real product.

Run `python scripts/qa.py` and `node scripts/test_dashboard.cjs` to repeat the data and dashboard logic checks.
