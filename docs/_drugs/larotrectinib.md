---
layout: default
title: Larotrectinib
parent: AI Predictions (L5)
nav_order: 353
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Larotrectinib: predicted new indication Multiple endocrine neoplasia (evidence level L5). Approved use: Solid tumours with an NTRK gene fusion that are locally advanced…"
monitor_inn: "Larotrectinib"
predicted_indications: ["multiple endocrine neoplasia", "HER2 positive breast carcinoma"]
---

# Larotrectinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Larotrectinib: From NTRK Fusion-Positive Solid Tumours to Multiple Endocrine Neoplasia
{: .text-alpha }

## One-Sentence Summary

Larotrectinib (Vitrakvi) is a selective TRK inhibitor, originally used to treat adult and paediatric solid tumours that carry an NTRK gene fusion.
The TxGNN model predicts it may be effective for **multiple endocrine neoplasia**, but support is weak: **1 clinical trial** (a broad basket trial that is not specific to this disease) and **2 publications** (a review and a mechanistic paper), none showing larotrectinib benefit in this condition.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Solid tumours with an NTRK gene fusion that are locally advanced, metastatic, or where surgical resection is likely to cause severe morbidity, with no satisfactory treatment options |
| Predicted New Indication | Multiple endocrine neoplasia |
| TxGNN Prediction Score | 0.9924 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for larotrectinib: "Larotrectinib is an inhibitor of the tropomyosin receptor kinases (TRK), TRKA, TRKB, and TRKC. In a broad panel of purified enzyme assays, larotrectinib inhibited TRKA, TRKB, and TRKC with IC 50 values between 5-11 nM. One other kinase TNK2 was inhibited at approximately 100-fold higher concentration." ([DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd), label version 2026-05-22; accessed 2026-11-19.) Based on known information, larotrectinib is a selective TRK inhibitor, and its efficacy in NTRK fusion-positive solid tumours is the basis of its approval. Mechanistically, it could apply to the new indication only in a narrow way.

The link is indirect. Multiple endocrine neoplasia (notably MEN2) is driven mainly by activating RET mutations, not NTRK fusions. Both are receptor tyrosine kinase-driven endocrine or thyroid tumours, and the literature on advanced thyroid cancer covers kinase inhibitors in general. However, nothing in the data shows that TRK inhibition helps in this disease. The 2024 paper on RET inhibitor resistance describes bypass resistance through other oncogenes, which may involve other kinase pathways, but it does not show a TRK-inhibitor benefit.

Any benefit would probably be limited to the rare tumours in these patients that happen to carry an NTRK fusion. Those tumours are already covered by the existing tumour-agnostic indication.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Phase 2 | Active, not recruiting | 6452 | NCI-MATCH: a large molecularly matched basket trial in advanced, refractory solid tumours, lymphomas and myelomas. It is not specific to MEN or to larotrectinib, and no larotrectinib arm or MEN-specific results are shown. Weak, indirect support only. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31322645](https://pubmed.ncbi.nlm.nih.gov/31322645/) | 2019 | Review | Endocrine Reviews | Overview of kinase inhibitors and other targeted therapies for advanced thyroid cancer, including mutation-specific approvals. |
| [38438731](https://pubmed.ncbi.nlm.nih.gov/38438731/) | 2024 | Preclinical/Mechanistic | NPJ Precision Oncology | Off-target (bypass) resistance to selective RET inhibitors in a medullary thyroid carcinoma patient. Does not show a benefit of TRK inhibition. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004919 | Vitrakvi | larotrectinib sulfate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-larotrectinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Vitrakvi (EMA product number EMEA/H/C/004919), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> VITRAKVI as monotherapy is indicated for the treatment of adult and paediatric patients with solid tumours that display a Neurotrophic Tyrosine Receptor Kinase (NTRK) gene fusion,
> - who have a disease that is locally advanced, metastatic or where surgical resection is likely to result in severe morbidity, and

Source: [Vitrakvi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/vitrakvi-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004919; product information updated 04/08/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-larotrectinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (selective TRK kinase inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions (typically haematological parameters and liver function) |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 interacting drugs in total; the 20 listed in the data compiled for this report are mostly Moderate, one is Major and one is Minor.
  - **Major**: Clarithromycin
  - **Moderate (examples)**: corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), aprepitant, omeprazole, cimetidine, pioglitazone, saxagliptin, cisapride, clotrimazole, dolasetron, dronabinol, eliglustat, naldemedine, naltrexone
  - **Minor**: Naloxegol

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but the evidence is indirect: one non-specific basket trial and two papers that do not test larotrectinib in multiple endocrine neoplasia. The disease is driven mainly by RET, not NTRK, and the only plausible benefit is in the rare NTRK fusion-positive tumours already covered by the existing indication.

<!-- review:begin eu-lic-20261106-larotrectinib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The disease is driven mainly by RET, not NTRK, and the only plausible benefit is in the rare NTRK fusion-positive tumours already covered by the existing indication. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-larotrectinib-2 -->

**To proceed, the following is needed:**
- Mechanism of action data and a clear rationale for TRK inhibition in RET-driven MEN
- Larotrectinib-specific results from the NCI-MATCH NTRK arm, or other trials in MEN patients with NTRK fusions
- Safety information from the SmPC (warnings and contraindications), which is currently a blocking gap

<!-- review:begin eu-lic-20261031-larotrectinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Safety information from the SmPC (warnings and contraindications), which is currently a blocking gap / Clarification of the EU regulatory status, since the only authorization is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-larotrectinib-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the EU regulatory status, since the only authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Vitrakvi added as a quotation | Added a sourced section | [Vitrakvi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/vitrakvi-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

