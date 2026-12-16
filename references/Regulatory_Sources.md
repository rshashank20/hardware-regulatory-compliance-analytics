# Regulatory Sources

Official sources used for the regulatory background, substance list, limits, and applicable dates in this project. All project data is simulated; the regulation itself is real and cited from official texts.

> **Screening vs. conformity:** This project performs internal substance *screening* against the limits below. Screening is not a legal determination of conformity. Conformity with Directive 2011/65/EU requires, among other things, complete technical documentation, correct application of exemptions, and an EU Declaration of Conformity by the manufacturer. Nothing in this project is legal advice.

## 1. Primary legislation

### 1.1 Directive 2011/65/EU (RoHS)

Directive 2011/65/EU of the European Parliament and of the Council of 8 June 2011 on the restriction of the use of certain hazardous substances in electrical and electronic equipment (RoHS recast).

- Accessible full text: https://www.legislation.gov.uk/eudr/2011/65
- The authoritative, consolidated version (including all amendments) is published on EUR-Lex, the official EU law portal. Always check the EUR-Lex consolidated text for the current version before relying on any provision, because annexes — especially the exemption lists in Annex III and Annex IV — are amended regularly.

Key provisions used in this project:

- **Article 4** — Member States shall ensure EEE placed on the market does not contain the substances listed in Annex II above the maximum concentration values tolerated by weight in homogeneous materials, subject to the exemptions in Annex III and Annex IV.
- **Annex II** — Restricted substances and maximum concentration values (see Section 3).
- **Annex III** — Applications exempted from the Article 4(1) restriction (general exemptions).
- **Annex IV** — Applications exempted for medical devices and monitoring and control instruments.
- **Homogeneous material** (Article 3 definition) — a material of uniform composition throughout, or a material consisting of a combination of materials that cannot be disjointed or separated into different materials by mechanical actions such as unscrewing, cutting, crushing, grinding, and abrasive processes. Limits apply at this level, which is why this project assesses substances per homogeneous material.

### 1.2 Commission Delegated Directive (EU) 2015/863 (phthalates amendment)

Commission Delegated Directive (EU) 2015/863 of 31 March 2015 amending Annex II to Directive 2011/65/EU as regards the list of restricted substances.

- EUR-Lex: https://eur-lex.europa.eu/eli/dir/2015/863/

This delegated directive added four phthalates to Annex II — bis(2-ethylhexyl) phthalate (DEHP), butyl benzyl phthalate (BBP), dibutyl phthalate (DBP), and diisobutyl phthalate (DIBP) — each with a maximum concentration value of 0.1% by weight in homogeneous materials. It took the RoHS restricted list from 6 to 10 substances.

## 2. Applicable dates

| Restriction | Applies from |
|---|---|
| Original 6 substances (Pb, Hg, Cd, Cr VI, PBB, PBDE) under Directive 2011/65/EU | In force for EEE within scope since the Directive's application dates (recast of the original 2002/95/EC regime); in-scope categories phased in per Article 4 and Annex I |
| 4 phthalates (DEHP, BBP, DBP, DIBP) — general EEE | **22 July 2019** |
| 4 phthalates — medical devices and monitoring/control instruments | **22 July 2021** |

The two phthalate dates come directly from Directive (EU) 2015/863: the restriction applies to EEE placed on the market from 22 July 2019, except medical devices and monitoring and control instruments, for which it applies from 22 July 2021.

Note: exemptions in Annex III and Annex IV have their own expiry/renewal dates, which change as the Commission reviews them. This project flags claimed exemptions for review rather than validating them against current exemption entries.

## 3. Limit verification table

Maximum concentration values tolerated by weight in homogeneous materials (Annex II, Directive 2011/65/EU as amended by Directive (EU) 2015/863). These are the exact limits used in `substance_assessments.regulatory_limit_percent`:

| Substance | Annex II limit | Limit used in this project | Match |
|---|---:|---:|---|
| Lead (Pb) | 0.1% | 0.1% | ✓ |
| Mercury (Hg) | 0.1% | 0.1% | ✓ |
| Cadmium (Cd) | 0.01% | 0.01% | ✓ |
| Hexavalent Chromium (Cr VI) | 0.1% | 0.1% | ✓ |
| Polybrominated Biphenyls (PBB) | 0.1% | 0.1% | ✓ |
| Polybrominated Diphenyl Ethers (PBDE) | 0.1% | 0.1% | ✓ |
| Bis(2-ethylhexyl) phthalate (DEHP) | 0.1% | 0.1% | ✓ |
| Butyl benzyl phthalate (BBP) | 0.1% | 0.1% | ✓ |
| Dibutyl phthalate (DBP) | 0.1% | 0.1% | ✓ |
| Diisobutyl phthalate (DIBP) | 0.1% | 0.1% | ✓ |

Cadmium is the only substance with a 0.01% limit; the other nine are 0.1%.

## 4. Supporting standards (IEC)

These are voluntary international standards, not legislation, but they describe how compliance is evidenced and measured in practice:

- **IEC 63000** — *Technical documentation for the assessment of electrical and electronic products with respect to the restriction of hazardous substances.* Describes the documentation a manufacturer compiles to demonstrate compliance, the types of supplier evidence (supplier declarations, material declarations, analytical test results), and how to evaluate the trustworthiness of that evidence. This project's evidence types (Supplier Declaration, Material Declaration (FMD), test reports) and documentation tracker follow this model.
- **IEC 62321 series** — *Determination of certain substances in electrotechnical products.* Standardised test methods for measuring levels of the regulated substances (screening and confirmatory analysis). In this project, laboratory test reports are one evidence type; no actual testing was performed, as all data is simulated.

## 5. How the sources map to the project

| Project element | Source |
|---|---|
| 10-substance list | Annex II, Directive 2011/65/EU as amended by Directive (EU) 2015/863 |
| Limits (Cd 0.01%, others 0.1%) | Annex II maximum concentration values |
| Assessment at homogeneous-material level | Article 3 definition, Directive 2011/65/EU |
| Exemption Review Required status | Annex III / Annex IV exemptions (claimed exemptions flagged, not validated) |
| Evidence types and documentation tracking | IEC 63000 documentation model |
| Test report evidence type | IEC 62321 test methods |
| Phthalate applicable dates | Directive (EU) 2015/863 (22 July 2019 / 22 July 2021) |

## 6. Disclaimer

This project is a simulated-data learning and portfolio exercise. It is not affiliated with IBM or any other company, and it does not assess any real product. Screening statuses are an internal triage aid only and are not a legal conformity determination, an EU Declaration of Conformity, or legal advice. For real compliance decisions, consult the current EUR-Lex consolidated text of Directive 2011/65/EU and qualified regulatory counsel.
