---
layout: default
title: Trametinib
parent: AI Predictions (L5)
nav_order: 634
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Trametinib: predicted new indication Choroideremia (evidence level L5). Approved use: Unresectable or metastatic BRAF V600-mutant melanoma"
monitor_inn: "Trametinib"
predicted_indications: ["choroideremia"]
---

# Trametinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Trametinib: From BRAF V600-Mutant Melanoma to Choroideremia
{: .text-alpha }

## One-Sentence Summary

Trametinib is a MEK1/2 inhibitor, originally used for BRAF V600-mutant melanoma (alone or with dabrafenib) and BRAF V600-mutant non-small cell lung cancer.
The TxGNN model predicts it may be effective for **choroideremia**, but **no clinical trials and no publications** currently support this prediction, so it is a computational signal only.
Many of the other top-ranked predictions are melanoma subtypes, where evidence is stronger (see the note below).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Unresectable or metastatic BRAF V600-mutant melanoma; adjuvant treatment of Stage III BRAF V600-mutant melanoma; advanced BRAF V600-mutant non-small cell lung cancer |
| Predicted New Indication | Choroideremia |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for trametinib: "Trametinib is a reversible inhibitor of mitogen-activated extracellular signal-regulated kinase 1 (MEK1) and MEK2 activation and of MEK1 and MEK2 kinase activity. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation." ([DailyMed: Mekinist (trametinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0002ad27-779d-42ab-83b5-bc65453412a1), label version 2026-05-07; accessed 2026-11-19.) Based on known information, trametinib is a MEK1/2 inhibitor (pharmacology data lists MAP2K1 and MAP2K2 as targets) that acts downstream of BRAF in the MAPK pathway, and its efficacy in BRAF V600-mutant melanoma is established.

For choroideremia, the link is weak. Choroideremia is an inherited retinal degeneration caused by loss of function of the CHM gene (REP1), and it is not a MAPK-driven disease. The data compiled for this report show no clear reason why MEK inhibition would help. The high score may reflect proximity in the knowledge network rather than a real biological mechanism.

**Note on other predictions:** Choroideremia is the top-ranked prediction by TxGNN score (0.9931), so it is the focus of this report. The scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for choroideremia.

---

## Literature Evidence

Currently no related literature available for choroideremia.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002643 | Mekinist | trametinib | Valid |
| EMEA/H/C/005886 | Spexotras | trametinib dimethyl sulfoxide | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-trametinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Mekinist (EMA product number EMEA/H/C/002643), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Melanoma
> Trametinib as monotherapy or in combination with dabrafenib is indicated for the treatment of adults and adolescents aged 12 years and older with unresectable or metastatic melanoma with a BRAF V600 mutation (see sections 4.4 and 5.1).

Source: [Mekinist — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/mekinist-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002643; product information updated 22/05/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-trametinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (MEK inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 17 records were retrieved, of which 15 are drug-drug interactions rated Moderate and 2 are target pharmacology entries (MAP2K1, MAP2K2). Moderate-level interacting drugs include dabrafenib, encorafenib, enzalutamide, apalutamide, brigatinib, erdafitinib, gilteritinib, idelalisib, tucatinib, midostaurin, fostamatinib, elagolix, isavuconazonium, lasmiditan and sarecycline.

For warnings and contraindications, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The choroideremia prediction rests on a computational score alone. There are no trials or publications, and choroideremia is caused by CHM loss of function rather than MAPK signalling, so a mechanism for MEK inhibition is not apparent.

<!-- review:begin eu-lic-20261106-trametinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no trials or publications, and choroideremia is caused by CHM loss of function rather than MAPK signalling, so a mechanism for MEK inhibition is not apparent. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-trametinib-1 -->

**To proceed, the following is needed:**
- A biological rationale linking MEK/MAPK inhibition to choroideremia, tested in preclinical models (for example, retinal pigment epithelium or patient-derived cells)
- Mechanism of action data and safety label information (warnings and contraindications) from the SmPC
- Assessment of ocular safety, since MEK inhibitors can cause retinal toxicity (this should be verified in the SmPC) and the target population already has retinal degeneration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mekinist (trametinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0002ad27-779d-42ab-83b5-bc65453412a1) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Mekinist added as a quotation | Added a sourced section | [Mekinist — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/mekinist-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

