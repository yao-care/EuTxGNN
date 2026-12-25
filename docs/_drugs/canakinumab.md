---
layout: default
title: Canakinumab
parent: AI Predictions (L5)
nav_order: 122
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Canakinumab: predicted new indication Hepatic infarction (evidence level L5). Approved use: Autoinflammatory periodic fever syndromes (CAPS, TRAPS, HIDS/MKD…"
monitor_inn: "Canakinumab"
predicted_indications: ["hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "syndrome with combined immunodeficiency", "periodic fever-infantile enterocolitis-autoinflammatory syndrome", "extracutaneous mastocytoma", "Blau syndrome", "monosomy X", "liver angiosarcoma"]
---

# Canakinumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Canakinumab: From Periodic Fever Syndromes to Hepatic Infarction
{: .text-alpha }

## One-Sentence Summary

Canakinumab (Ilaris) is an anti-interleukin-1β antibody, originally used to treat autoinflammatory periodic fever syndromes, Still's disease and gouty arthritis.
The TxGNN model predicts it may be effective for **hepatic infarction**, but **no clinical trials and no publications** currently support this prediction.
It rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Autoinflammatory periodic fever syndromes (CAPS, TRAPS, HIDS/MKD, FMF), Still's disease (AOSD and SJIA), and gouty arthritis |
| Predicted New Indication | Hepatic infarction |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for canakinumab: "Canakinumab is a human monoclonal anti-human IL-1β antibody of the IgG1/κ isotype. Canakinumab binds to human IL-1β and neutralizes its activity by blocking its interaction with IL-1 receptors, but it does not bind IL-1α or IL-1 receptor antagonist (IL-1ra)." ([DailyMed: Ilaris (canakinumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d271f3b-e4f9-4d80-8dcf-28d49123f80e), label version 2026-06-08; accessed 2026-11-19.) Canakinumab is known as a monoclonal antibody that neutralizes IL-1β, and its efficacy in IL-1β-driven autoinflammatory diseases is established. Mechanistically, it could in theory be applicable to inflammation-related conditions in other organs.

The link to hepatic infarction is weak. Hepatic infarction is mainly an ischemic or vascular event, not a primary autoinflammatory disease. Any connection would be speculative, for example inflammation-driven thrombosis. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. No similarity analysis between the original and predicted indications has been completed.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001109 | Ilaris | canakinumab | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-canakinumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ilaris (EMA product number EMEA/H/C/001109), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Periodic fever syndromes
> Ilaris is indicated for the treatment of the following autoinflammatory periodic fever syndromes in adults, adolescents and children aged 2 years and older:
> Cryopyrin-associated periodic syndromes

Source: [Ilaris — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ilaris-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001109; product information updated 05/05/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-canakinumab-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 records, of which the 20 reviewed here are mostly Moderate.
  - Corticosteroids (hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, budesonide, triamcinolone): Moderate
  - Simvastatin: Moderate
  - Anticoagulants (warfarin, dicoumarol, apixaban, rivaroxaban): Moderate
  - Radioimmunotherapy agents (ibritumomab tiuxetan, tositumomab, I-131 tositumomab, I-131 iobenguane): Moderate
  - Zinc salts (acetate, gluconate, sulfate): Minor

Please refer to the SmPC for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. There are no trials or publications, and the mechanistic link to an ischemic or vascular liver event is speculative.

<!-- review:begin eu-lic-20261106-canakinumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no trials or publications, and the mechanistic link to an ischemic or vascular liver event is speculative. The EU authorization is also recorded as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-canakinumab-1 -->

**To proceed, the following is needed:**
- Mechanistic evidence for IL-1β involvement in hepatic infarction, and a completed similarity analysis against the original indications
- Preclinical or observational data in hepatic infarction
- Verification of the current EU authorization status
- Warnings and contraindications from the SmPC
- A safety assessment for the target population, given the anticoagulant and corticosteroid interactions
- Route-of-administration compatibility assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also recorded as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ilaris (canakinumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d271f3b-e4f9-4d80-8dcf-28d49123f80e) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ilaris added as a quotation | Added a sourced section | [Ilaris — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ilaris-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

