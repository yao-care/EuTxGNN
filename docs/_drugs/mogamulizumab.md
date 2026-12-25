---
layout: default
title: Mogamulizumab
parent: AI Predictions (L5)
nav_order: 414
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Mogamulizumab: predicted new indication Prostatic urethra urothelial carcinoma (evidence level L5). Approved use: Adult patients with mycosis fungoides (MF) or Sézary syndrome (SS) wh…"
monitor_inn: "Mogamulizumab"
predicted_indications: ["prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant", "renal pelvis papillary urothelial carcinoma", "human herpesvirus 8-related tumor", "ectomesenchymoma", "malignant cutaneous granular cell skin tumor"]
---

# Mogamulizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Mogamulizumab: From Mycosis Fungoides/Sézary Syndrome to Prostatic Urethra Urothelial Carcinoma
{: .text-alpha }

## One-Sentence Summary

Mogamulizumab (Poteligeo) was originally used to treat adult patients with mycosis fungoides or Sézary syndrome who have received at least one prior systemic therapy.
The TxGNN model predicts it may be effective for **prostatic urethra urothelial carcinoma**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the computational model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Adult patients with mycosis fungoides (MF) or Sézary syndrome (SS) who have received at least one prior systemic therapy |
| Predicted New Indication | Prostatic urethra urothelial carcinoma |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mogamulizumab: "Mogamulizumab-kpkc is a defucosylated, humanized IgG1 kappa monoclonal antibody that binds to CCR4, a G protein-coupled receptor for CC chemokines that is involved in the trafficking of lymphocytes to various organs. Non-clinical in vitro studies demonstrate mogamulizumab-kpkc binding targets a cell for antibody-dependent cellular cytotoxicity (ADCC) resulting in depletion of the target cells." ([DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f), label version 2026-03-02; accessed 2026-11-19.) Based on general knowledge, mogamulizumab is an anti-CCR4 monoclonal antibody. It depletes CCR4-positive cells, including effector regulatory T cells (Tregs), through enhanced antibody-dependent cellular cytotoxicity (ADCC). Its efficacy in MF/SS, which are cutaneous T-cell lymphomas, is the basis of its original approval.

The link to urothelial carcinoma is theoretical. Removing Tregs from the tumour microenvironment could strengthen antitumour immunity, and immunotherapy is already established in urothelial cancers. However, no CCR4-specific data for these tumours were available, and the original mechanism field is incomplete. The connection therefore rests on the TxGNN prediction (score 0.994, rank 5962) alone and would need preclinical validation, such as confirming CCR4+ Treg infiltration in these tumours.

Other high-scoring predictions follow the same pattern. They include several urothelial entities (kidney pelvis sarcomatoid transitional cell carcinoma, sarcomatoid bladder urothelial carcinoma, renal pelvis papillary urothelial carcinoma, and transitional cell carcinoma), HHV-8-related tumours and Richter syndrome. All have no supporting trials or literature.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004232 | Poteligeo | mogamulizumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-mogamulizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Poteligeo (EMA product number EMEA/H/C/004232), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> POTELIGEO is indicated for the treatment of adult patients with mycosis fungoides (MF) or Sézary syndrome (SS) who have received at least one prior systemic therapy.

Source: [Poteligeo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/poteligeo-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004232; product information updated 20/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-mogamulizumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted immunotherapy (anti-CCR4 monoclonal antibody), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

Label warnings and contraindications were not available in the data compiled for this report. Please refer to the SmPC for safety information.

**Drug Interactions**: 83 interactions were identified. The listed examples below are from the first 20 entries returned.
- **Major**: Deferiprone, Samarium (153Sm) lexidronam, Adalimumab, Baricitinib
- **Moderate**: Strontium chloride Sr-89, Roflumilast, Chloramphenicol (including ophthalmic), Zidovudine, Clostridium tetani toxoid antigen, Alefacept, Alemtuzumab, Anakinra, Anthrax vaccine, Azathioprine, Canakinumab
- **Minor**: Zinc sulfate, zinc acetate, zinc gluconate, zinc chloride

Many of these are immunosuppressants or vaccines, so combined immune effects warrant careful review. Treg depletion may also carry infection or immune-related risks in immunocompromised patients.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score (0.9944), with no clinical trials or literature (Evidence Level L5). The mechanistic link is hypothetical.

<!-- review:begin eu-lic-20261106-mogamulizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The mechanistic link is hypothetical, and the EU authorization for the original indication is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-mogamulizumab-1 -->

**To proceed, the following is needed:**
- Full mechanism of action data, and preclinical evidence of CCR4+ Treg involvement in urothelial carcinoma
- Package insert warnings and contraindications (blocking for safety screening)
- Clarification of current availability
- Literature and trial registry searches targeted at CCR4 or Treg depletion in urothelial tumours
- Assessment of route and formulation compatibility for the new indication

<!-- review:begin eu-lic-20261106-mogamulizumab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the reason for the cancelled EU authorization and current availability" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-mogamulizumab-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and the EU authorization for the original indication is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "the reason for the cancelled EU authorization and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Poteligeo added as a quotation | Added a sourced section | [Poteligeo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/poteligeo-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

