# Hardware Product Regulatory Compliance Analytics

**An entry-level environmental compliance and supply-chain analytics case study | Excel + Power BI build package**

R. Shashank · Industrial Engineering & Management · B.M.S. College of Engineering

All organizations, suppliers, test/declaration references and numbers are simulated. This is not IBM data or professional compliance certification. The snapshot date is **1 December 2026**.

## Business problem

A hardware manufacturer must identify restricted-substance exceedances and missing supplier evidence before product release. Components may be used by several finished products; a single unresolved issue can therefore affect several products. The project connects component and material records, RoHS limits, supplier documents and corrective actions into one review queue.

## Results at a glance

| Metric | Result | Interpretation |
|---|---:|---|
| Components / suppliers | 150 / 25 | Unique component and supplier IDs |
| Homogeneous materials / assessment pairs | 300 / 3,000 | All ten modeled Annex II substances listed for every material |
| Component substance-screen pass | 30 / 150 (20.0%) | All modeled material–substance rows passed |
| Potential non-compliance | 24 components | At least one modeled exceedance without an exemption claim |
| Exemption review | 6 components | Worst recorded issue is an above-limit claim needing review |
| Insufficient evidence | 90 components | Worst recorded issue is absent concentration or evidence |
| Component readiness | 134 require review | Screening gap, document gap or open action |
| Product exposure | 8 / 8 products | At least one BOM component requires review |
| Document readiness | 220 / 300 (73.3%) | Current and verified; 80 not ready |
| Open actions / overdue | 56 / 38 | 15 of 71 closed as of the snapshot |
| Flagged components with no action | 49 | New corrective-action coverage needed |

The 3,000 pairs include 2,733 passing records, 30 potential non-compliance records, 14 exemption-review records and 223 insufficient-evidence records. The 91.1% pair pass rate is not the 20% component pass rate; each component has 20 pairs and the worst result controls the component screen.

## Methodology

1. Model the product BOM, 150 purchased components, and two illustrative homogeneous materials per component. Map each material to all ten restricted-substance records.
2. Look up the general EU RoHS maximum concentration by weight: cadmium 0.01%; nine others 0.1%. The values in the data are percentage points: 0.1 means 0.1%, or 1,000 ppm.
3. Assess each pair: above limit without a claim means **Potential Non-Compliance**; above limit with a claim means **Exemption Review Required**; missing concentration/reference/evidence type means **Insufficient Evidence**; otherwise at or below the limit means **Pass Screening**. A modeled exceedance is investigated even if its evidence is incomplete.
4. Roll up by worst status: exceedance > exemption review > insufficient evidence > pass. No averaging. All twenty modeled pairs must be present for a component to pass in the Excel calculation.
5. Independently check the two modeled document requirements per component. A document is ready only when current and verified. The review interval is an internal scenario policy, not a RoHS statutory expiry.
6. Route highest priorities first. Critical = exceedance + high component criticality or presence in at least three products; High = other exceedance, exemption claim, overdue action, or high-criticality evidence gap; Medium = remaining evidence/document/action gap; Low = none of these.
7. Use the BOM to identify affected products. Review-required is an internal triage decision, not a legal release approval.

## Dashboard

Open **[Hardware_Compliance_Dashboard.html](assets/Hardware_Compliance_Dashboard.html)** locally in a modern browser. It works offline, with supplier/country/product/category/status/risk filters, a substance filter on the material page, searchable detail tables, CSV export and per-component drill-down. The dashboard shows a frozen synthetic snapshot. The Excel workbook is separate and contains editable inputs and formula-driven screening, readiness, and counts.

Three views: Executive overview; Product & material analysis; Documentation & actions. A native Power BI report has **not** been created; use the [Power BI Desktop guide](powerbi/README.md) and provided CSVs, DAX and JSON theme to build one.

## Practical recommendations

- Investigate the 44 above-limit cases; verify claimed exemptions against exact application, legal scope and expiry.
- Request missing composition evidence for the 223 insufficient-evidence pairs; don't assume compliance.
- Escalate 38 overdue actions, and create actions for the 49 screening-flagged components with no recorded action.
- Request and verify missing or overdue component documents; never interpret a closed administrative action as resolved material screening without updated evidence.
- Review all eight product BOMs with compliance and engineering before any release decision.

## Repository map

- `data/raw/` — revised synthetic inputs; `data/processed/` — material, component and product rollups; `data/source_snapshot/` — preserved Muse source inputs before the revision.
- `excel/` — formula workbook.
- `powerbi/` — Desktop import package, model, measures, layout instructions and theme.
- `assets/` — offline dashboard and data-derived previews.
- `documentation/` — management report, original scenario SOP, checklist and data dictionary.
- `interview-preparation/` — fast-track study guide and interview examples.
- `scripts/` — reproducible data and dashboard builds, QA.
- `references/` — official regulatory source links.

## Reproduction

Run `python scripts/build_revision.py` and `python scripts/build_dashboard.py` from the repository. These are developer-side build utilities; no Python is needed to use the dashboard or Excel workbook. The workbook and documentation are delivered for this fixed snapshot. To rebuild the workbook, the provided JS builder needs the artifact-tool environment (not Power BI); opening or updating the delivered workbook only requires Excel.

## Scope and limitations

The revised dataset explicitly lists the 1,180 material–substance combinations absent from the original simulation. Most of these have newly simulated low concentrations and declaration IDs, and a seeded subset is deliberately left without evidence; they are not recovered laboratory results. Unsupported non-use assumptions are marked insufficient evidence, and seven action closures after the snapshot are treated as open as of that date. No real test reports, declarations or confidential employer SOPs are included.

The modeled materials do not represent an exhaustive teardown of actual hardware or exhaustive legal scope analysis. Exemptions are not decided automatically. IEC 63000 concerns technical documentation; IEC 62321 concerns analytical test methods. The project does not perform laboratory testing, formal conformity assessment, certification, CE marking, REACH/WEEE or battery-specific compliance. Regulatory requirements and exemptions must be reviewed for actual products by authorized experts.

**Sources:** EU Directive 2011/65/EU and Delegated Directive (EU) 2015/863 (Annex II): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015L0863. See `references/Regulatory_Sources.md` for other references.

## Resume bullets — use after hands-on review

- Analyzed a simulated hardware supply chain of 150 components from 25 suppliers, screening 3,000 material–substance combinations across 300 homogeneous materials against EU RoHS limits.
- Developed an Excel-based compliance review model and interactive analytics dashboard to identify 24 potentially non-compliant components, 90 with insufficient evidence and 8 products exposed to review-required components.
- Tracked 300 compliance documentation records and 71 corrective actions, highlighting 80 documentation gaps and 38 overdue actions; developed an internal assessment SOP and audit-readiness checklist.

Only state that you built a Power BI report once you actually reproduce and verify it in Desktop. Be honest about tools used and the AI-assisted project development.
