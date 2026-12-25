---
layout: default
title: Cabozantinib
parent: AI Predictions (L5)
nav_order: 119
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Cabozantinib: predicted new indication Liposarcoma (evidence level L5). Approved use: Progressive…"
monitor_inn: "Cabozantinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "angiolipoma"]
---

# Cabozantinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Cabozantinib: From Medullary Thyroid Carcinoma to Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Cabozantinib is a multi-kinase inhibitor originally authorised in the EU for progressive, unresectable locally advanced or metastatic medullary thyroid carcinoma.
The TxGNN model predicts it may be effective for **liposarcoma**, with **1 clinical trial** (a mixed soft tissue sarcoma study) and **1 publication** (a Phase 1 study) currently supporting this direction.
Evidence for this top-ranked prediction is limited, and the data compiled for this report show stronger evidence for renal cell carcinoma subtypes (see below).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Progressive, unresectable locally advanced or metastatic medullary thyroid carcinoma |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold (treat as a research question) |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cabozantinib: "In vitro biochemical and/or cellular assays have shown that cabozantinib inhibits the tyrosine kinase activity of MET, VEGFR-1, -2 and -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3, and TIE-2. These receptor tyrosine kinases are involved in both normal cellular function and pathologic processes such as oncogenesis, metastasis, tumor angiogenesis, drug resistance, and maintenance of the tumor microenvironment." ([DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5), label version 2025-10-19; accessed 2026-11-19.) Based on the target profile described in the evidence review, cabozantinib inhibits VEGFR2, MET and AXL. These kinases drive angiogenesis and tumour survival signalling, and are relevant in several solid tumours, including soft tissue sarcomas.

Its efficacy in medullary thyroid carcinoma has been established, and mechanistically it may be applicable to liposarcoma. However, the link is plausible but not subtype-specific. Available clinical data come from mixed sarcoma populations, not liposarcoma alone.

Note that lower-ranked predictions have more evidence than the top-ranked one. Unclassified renal cell carcinoma (L2, Phase 2 trials and published Phase 2 results with nivolumab) and renal carcinoma overall (L1, Phase 3 trials) are better supported. Renal carcinoma is already an approved indication for cabozantinib elsewhere, so it is not strictly a repurposing finding.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) | Phase 2 | Active, not recruiting | 66 | Randomised study of ipilimumab + nivolumab with or without cabozantinib in advanced soft tissue sarcoma. Not liposarcoma-specific, and no results yet (expected completion 2028). |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41770651](https://pubmed.ncbi.nlm.nih.gov/41770651/) | 2026 | Phase 1 trial | Am J Clin Oncol | Neoadjuvant cabozantinib with radiation therapy in extremity sarcomas. It evaluated safety, given concerns about fistula or perforation risk with concurrent radiotherapy. Cabozantinib has shown activity in multiple soft tissue sarcoma subtypes. |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002640 | Cometriq | cabozantinib | Valid |
| EMEA/H/C/004163 | Cabometyx | cabozantinib (s)-malate | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-cabozantinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Cabometyx (EMA product number EMEA/H/C/004163), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Renal cell carcinoma (RCC)
> CABOMETYX is indicated as monotherapy for advanced renal cell carcinoma

Source: [Cabometyx — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cabometyx-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004163; product information updated 15/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-cabozantinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (multi-kinase inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 records. The first 20 reviewed include these **Major** interactions:
  - Acetylsalicylic acid
  - Cisapride
  - Clarithromycin
  - Dolasetron
  - Granisetron
  - Levofloxacin

<!-- review:begin eu-lic-20261106-cabozantinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The authorisation status is cancelled. The data compiled for this report suggest the "Cancelled only" status may reflect a labelling artefact for a specific product and should be verified." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cabozantinib-1 -->

  Several **Moderate** interactions were also listed, including loperamide, aprepitant, dexamethasone, bisacodyl, clotrimazole and various laxatives.

- **Additional note**: A Phase 1 sarcoma study (PMID 41770651) specifically examined the fistula and perforation risk when cabozantinib is combined with radiotherapy.

Please refer to the SmPC for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The liposarcoma prediction has a high model score, but its supporting evidence is a single Phase 2 trial in mixed soft tissue sarcoma and one Phase 1 safety study. Neither is liposarcoma-specific, and no efficacy results are available. The sub-ranked predictions for ovarian myxoid liposarcoma, amyotrophic lateral sclerosis, polymicrogyria and angiolipoma have no supporting evidence and should remain on hold.

**To proceed, the following is needed:**
- Liposarcoma-specific efficacy data, such as subtype-stratified results from NCT05836571 or a dedicated liposarcoma trial
- Detailed mechanism of action data (MOA)
- EU safety information (warnings and contraindications) from the SmPC
- A separate evaluation of the renal cell carcinoma indications. Unclassified RCC has Phase 2 evidence and could be considered "Proceed with Guardrails", while renal carcinoma overall has Phase 3 evidence but is not a true repurposing case.

<!-- review:begin eu-lic-20261106-cabozantinib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "EU safety information (warnings and contraindications) from the SmPC / Verification of the "Cancelled only" EU market status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cabozantinib-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The authorisation status is cancelled. The data compiled for this report suggest the "Cancelled only" status may reflect a labelling artefac" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Verification of the "Cancelled only" EU market status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Cabometyx added as a quotation | Added a sourced section | [Cabometyx — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cabometyx-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

