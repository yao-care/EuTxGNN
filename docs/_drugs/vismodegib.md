---
layout: default
title: Vismodegib
parent: AI Predictions (L5)
nav_order: 672
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Vismodegib: predicted new indication Medulloblastoma with extensive nodularity (evidence level L5). Approved use: Symptomatic metastatic basal cell carcinoma…"
monitor_inn: "Vismodegib"
predicted_indications: ["medulloblastoma with extensive nodularity", "xeroderma pigmentosum", "annular epidermolytic ichthyosis", "epidermolysis bullosa simplex with mottled pigmentation", "Brenner tumor", "cutaneous adenocystic carcinoma", "prostate leiomyoma", "benign neoplasm of sweat gland"]
---

# Vismodegib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Vismodegib: From Basal Cell Carcinoma to Medulloblastoma with Extensive Nodularity
{: .text-alpha }

## One-Sentence Summary

Vismodegib is an oral Hedgehog pathway (SMO) inhibitor, originally used to treat symptomatic metastatic or locally advanced basal cell carcinoma that cannot be treated with surgery or radiotherapy.
The TxGNN model predicts it may be effective for **medulloblastoma with extensive nodularity**.
However, **no clinical trials and no publications** currently support this specific prediction, so it rests on the model score and mechanistic reasoning alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Symptomatic metastatic basal cell carcinoma, or locally advanced basal cell carcinoma inappropriate for surgery or radiotherapy |
| Predicted New Indication | Medulloblastoma with extensive nodularity |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Vismodegib blocks Smoothened (SMO), a key protein in the Hedgehog signaling pathway. In basal cell carcinoma, this pathway is constantly switched on, usually through PTCH1 loss or SMO activating mutations. Blocking SMO removes the growth signal that drives these tumors.

Medulloblastoma, especially the SHH-activated subgroup, is also driven by abnormal Hedgehog signaling (PTCH1, SMO or SUFU alterations). The "extensive nodularity" subtype is strongly associated with SHH activation. The shared pathway makes the prediction biologically plausible.

Several caveats apply:
- No trials or literature for this specific entity were found in the data compiled for this report.
- SMO inhibitors carry known concerns about premature growth plate fusion in children. This matters because medulloblastoma often affects pediatric patients.
- The support is purely a model prediction.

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
| EMEA/H/C/002602 | Erivedge | vismodegib | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-vismodegib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Erivedge (EMA product number EMEA/H/C/002602), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Erivedge is indicated for the treatment of adult patients with:
> symptomatic metastatic basal cell carcinoma locally advanced basal cell carcinoma inappropriate for surgery or radiotherapy (see section 5.1).

Source: [Erivedge — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/erivedge-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002602; product information updated 22/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-vismodegib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (Hedgehog pathway / SMO inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions. Teratogenicity precautions apply to this drug class. |

---

## Safety Considerations

- **Drug Interactions**: 56 interactions were identified. The only moderate-level interaction in the listed results is **clarithromycin**. The rest are minor and mostly involve acid-reducing agents and antacids, such as H2 blockers (famotidine, ranitidine, cimetidine, nizatidine), proton pump inhibitors (omeprazole, esomeprazole, lansoprazole, pantoprazole, rabeprazole, dexlansoprazole), and magnesium, aluminum, calcium and sodium-based antacids.
- **Class-related concerns**: Premature growth plate fusion in pediatric patients is a known concern for SMO inhibitors. Teratogenicity precautions are required. Commonly reported adverse effects include muscle spasms, alopecia, dysgeusia and weight loss.

Please refer to the SmPC for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanistic link between SMO inhibition and SHH-driven medulloblastoma is plausible. However, there are no trials or publications for this specific entity, the evidence level is L5, and pediatric growth-plate toxicity is a significant concern.

<!-- review:begin eu-lic-20261031-vismodegib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "However, there are no trials or publications for this specific entity, the evidence level is L5, and pediatric growth-plate toxicity is a significant concern. The only EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-vismodegib-1 -->

**To proceed, the following is needed:**
- Preclinical or clinical evidence in SHH-activated medulloblastoma, particularly the extensive nodularity subtype
- A pediatric safety assessment, especially for growth plate effects
- Confirmation of the current EU authorization status
- Detailed mechanism of action and SmPC warnings and contraindications to complete the safety screening

**Note on other predictions:** Among the other model predictions, the broader "skin cancer" category has the strongest support (L2, Phase 2 trials, European guidelines). However, it largely overlaps with vismodegib's original basal cell carcinoma indication, so it is not a true repurposing. Xeroderma pigmentosum has case-report-level evidence (L4) of vismodegib clearing basal cell carcinomas in affected patients.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Erivedge added as a quotation | Added a sourced section | [Erivedge — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/erivedge-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

