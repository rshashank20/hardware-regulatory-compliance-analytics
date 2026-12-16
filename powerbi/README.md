# Power BI Desktop build package

The CSVs in `data_model/` are the final **synthetic** snapshot. Unlike the browser dashboard, this package is not a native .pbix report. The relationships, measures and layout below are ready to reproduce in Power BI Desktop on Windows; they have not been executed inside Power BI in this environment.

## 1. Import

Open Power BI Desktop > Get Data > Text/CSV. Import these nine CSVs from `data_model/`, using the filename (without extension) as the exact table name.

- supplier_master (supplier dimension)
- component_compliance_summary (component dimension + precomputed status)
- product_compliance_summary (product dimension)
- product_bom (one product–component usage per row)
- material_compliance_summary (material dimension)
- substance_assessments (material/substance fact)
- documentation_tracker (document fact)
- corrective_actions (action fact)
- regulatory_reference (substance dimension)

In Power Query, set IDs, statuses, country and names to text; concentration and regulatory limit to decimal number in **percentage points** (0.1 means 0.1%, do not set built-in percentage format); quantity/count fields to whole number; date fields to Date. Keep empty concentrations as null. Disable automatic relationship detection if suggested. Do not also load duplicate raw component/product/material master tables. Select Close & Apply.

## 2. Create these active relationships only

| One side | Many side | Join | Direction |
|---|---|---|---|
| supplier_master | component_compliance_summary | supplier_id | Single |
| component_compliance_summary | material_compliance_summary | component_id | Single |
| material_compliance_summary | substance_assessments | material_id | Single |
| regulatory_reference | substance_assessments | substance_name | Single |
| component_compliance_summary | documentation_tracker | component_id | Single |
| component_compliance_summary | corrective_actions | component_id | Single |
| product_compliance_summary | product_bom | product_id | Single |
| component_compliance_summary | product_bom | component_id | Both |

The single bidirectional bridge edge enables product selection to filter unique components, then assessments, documents and actions. The directed model is a tree: no duplicate supplier/assessment/summary edges. Do not add other joins. Component filters may restrict BOM usages, but they do not rewrite whole-product screening status. For products affected by filtered components, count distinct IDs in the BOM. Substance selection is intentionally restricted to assessment visuals, not component readiness KPIs. See Microsoft relationships guidance: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships

## 3. Add measures

Use Modeling > New Measure, one measure at a time, from `dax_measures.md`. Set rate measures to Percentage (one decimal). Use only distinct component IDs for component counts. Load `Compliance_Theme.json` via View > Themes > Browse for themes.

## 4. Build the report

Use a 16:9 report canvas, white canvas over a light gray background, deep navy section headers and consistent status colors. Use the interactive HTML in `../assets/` as the visual layout reference, not a .pbix substitute.

**Page 1: Executive overview** (five Card visuals):
Total Components (150), Passing Components (30), Potentially Non-Compliant (24), Review Required (134), Products Exposed (8).
- Horizontal bar chart: component_screening_status / Total Components
- Horizontal bar chart: supplier_name / Review Required; sort descending; Top 7
- Table: component ID/name/country, screening status, risk priority, document gaps, open actions, review readiness
- Slicers: supplier name, country, product name, component category, risk priority, screening status

**Page 2: Product & material**
- Cards: Assessment Pairs (3,000), Passing Assessments (2,733), Exceedance Cases (44), Evidence Gaps (223), Exemption Cases (14)
- Bar: substance name / Exceedance Cases
- Bar: product name / Review-Required BOM Usages
- Data table: component ID, material ID/name, substance, concentration, limit, assessment status, evidence reference
- Use regulatory_reference[substance_name] slicer; Format > Edit interactions > None on Product Exposure bar (the slicer has no filter path to BOM anyway). Use synced supplier/product/component filters if desired.

**Page 3: Documentation & actions**
- Cards: Required Documents (300), Ready Documents (220), Document Gaps (80), Overdue Actions (38), Action Closure Rate (21.1%)
- Bar: document_readiness / Required Documents
- Bar: responsible_department / Open Actions
- Table: action ID, component ID, issue, severity, owner, target date, action status

Add a component drillthrough page if desired: filter by component ID from component_compliance_summary. Show material assessments, document tracker and action tracker. Do not claim legal conformity.

## 5. Validate and save

1. Confirm baseline metrics match above and `../data/metrics.json`.
2. Filter one supplier: unique component counts should shrink; document and assessment facts must shrink accordingly.
3. Filter one product: use BOM component count to verify report component counts. Test a shared component; it must not double-count across products.
4. Select cadmium on Page 2: 300 records before other filters. Do not alter broad component screening status.
5. Check 0.01 represents 0.01%, not 1%, and null concentration never converts to zero.
6. Save the report as `Hardware_Compliance_Analytics.pbix` in your own Windows environment.

Data refresh: run the revision scripts only when intentionally regenerating the synthetic scenario, then refresh CSVs and recalculate. Editing the Excel workbook does not update CSVs/Power BI automatically.
