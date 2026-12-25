---
layout: default
title: Catumaxomab
parent: AI Predictions (L5)
nav_order: 135
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Catumaxomab: predicted new indication Severe nonproliferative diabetic retinopathy (evidence level L5). Approved use: Intraperitoneal treatment of malignant ascites in adults with EpCAM-p…"
monitor_inn: "Catumaxomab"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "drug-induced osteoporosis", "diabetic retinopathy"]
---

# Catumaxomab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Catumaxomab: From Malignant Ascites in EpCAM-Positive Carcinomas to Severe Nonproliferative Diabetic Retinopathy
{: .text-alpha }

## One-Sentence Summary

Catumaxomab is a bispecific antibody (EpCAM x CD3), originally used for intraperitoneal treatment of malignant ascites in adults with EpCAM-positive carcinomas.
The TxGNN model predicts it may be effective for **severe nonproliferative diabetic retinopathy**, but **no clinical trials and no publications** currently support this prediction, and the proposed mechanism is implausible.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Intraperitoneal treatment of malignant ascites in adults with EpCAM-positive carcinomas who are not eligible for further systemic anticancer therapy |
| Predicted New Indication | Severe nonproliferative diabetic retinopathy |
| TxGNN Prediction Score | 0.9964 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 2) |
| Number of Authorizations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of catumaxomab as: T cell surface glycoprotein CD3 cross-linking agent; Epithelial cell adhesion molecule cross-linking agent ([ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581), CC BY-SA 3.0; accessed 2026-11-19.) Pharmacology data indicate that catumaxomab is a trifunctional bispecific antibody that targets EpCAM on tumour cells and CD3 (CD3E) on T cells. It redirects T cells and accessory immune cells to kill EpCAM-positive cancer cells.

This mechanism does not fit the predicted indication. Diabetic retinopathy is a non-neoplastic microvascular disease driven by hyperglycaemia-related vascular damage, VEGF signalling and inflammation, not by EpCAM-positive cell populations. Immune-mediated cytotoxic killing is not a plausible therapy for it. Intraperitoneal dosing and the risk of cytokine release also make use in a chronic eye condition unrealistic.

The high TxGNN score (0.9964) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Without supporting trials or literature, it should be treated as a model artefact rather than a credible lead.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005697 | Korjuny | catumaxomab | Valid |
| EMEA/H/C/000972 | Removab | catumaxomab | Withdrawn |

<!-- licenses:end -->

Reference data note that an earlier EMA approval (as Removab) was withdrawn at the marketing authorisation holder's request in 2017 for commercial reasons, and that the drug was re-authorised in early 2025.

<!-- review:begin eu-lic-20261106-catumaxomab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Reference data note that an earlier EMA approval (as Removab) was withdrawn at the marketing authorisation holder's request in 2017 for commercial reasons, and that the drug was re-authorised in early 2025. The compiled regulatory record, however, currently shows the license as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-catumaxomab-1 -->

<!-- review:begin eu-lsmpc-20261225-catumaxomab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Korjuny (EMA product number EMEA/H/C/005697), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Korjuny is indicated for the intraperitoneal treatment of malignant ascites in adults with epithelial cellular adhesion molecule (EpCAM)-positive carcinomas, who are not eligible for further systemic anticancer therapy.

Source: [Korjuny — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/korjuny-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005697; product information updated 06/05/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-catumaxomab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (bispecific T-cell-engaging antibody) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions. Cytokine-release-related reactions are a recognised concern for this class. |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: One pharmacology entry was recorded. The target is CD3E, which is the intended site of action rather than a classical drug-drug interaction. No interaction severity level is available.
- **Class-related concern**: Because it activates T cells, cytokine release and systemic inflammatory reactions are plausible, and this is unfavourable for a chronic non-oncology setting.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no trials or publications, the mechanism (T-cell redirection against EpCAM-positive cells) does not match the biology of diabetic retinopathy, and the safety profile is unfavourable.

<!-- review:begin eu-lic-20261106-catumaxomab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no trials or publications, the mechanism (T-cell redirection against EpCAM-positive cells) does not match the biology of diabetic retinopathy, and the safety profile is unfavourable. The only EU authorisation on record is cancelled, which also limits practical access." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-catumaxomab-2 -->

**To proceed, the following is needed:**
- Any preclinical or mechanistic evidence linking EpCAM/CD3 engagement to retinal disease (none is currently identified)
- The SmPC warnings and contraindications (a blocking data gap for safety screening)
- Structured mechanism of action data from DrugBank
- Clarification of the current EU authorisation status
- If the programme is redirected, prioritise the EpCAM-expressing candidates (e.g., urothelial carcinomas), starting with confirmation of EpCAM expression and a suitable delivery route

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The compiled regulatory record, however, currently shows the license as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The only EU authorisation on record is cancelled, which also limits practical access" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in a structured form" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Korjuny added as a quotation | Added a sourced section | [Korjuny — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/korjuny-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

