---
layout: default
title: Ocrelizumab
parent: AI Predictions (L5)
nav_order: 441
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Ocrelizumab: predicted new indication HER2 positive breast carcinoma (evidence level L5). Approved use: Relapsing forms of multiple sclerosis (RMS) with active disease"
monitor_inn: "Ocrelizumab"
predicted_indications: ["HER2 positive breast carcinoma", "progesterone-receptor positive breast cancer", "normal breast-like subtype of breast carcinoma", "breast tumor luminal A or B", "progesterone-receptor negative breast cancer"]
---

# Ocrelizumab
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

## Ocrelizumab: From Multiple Sclerosis to HER2 positive breast carcinoma
{: .text-alpha }

## One-Sentence Summary

Ocrelizumab is an anti-CD20 antibody originally used to treat relapsing forms of multiple sclerosis (RMS) and early primary progressive multiple sclerosis (PPMS).
The TxGNN model predicts it may be effective for **HER2-positive breast carcinoma**, but there are currently **0 clinical trials** and **0 publications** that address this indication, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Relapsing forms of multiple sclerosis (RMS) with active disease; early primary progressive multiple sclerosis (PPMS) |
| Predicted New Indication | HER2 positive breast carcinoma |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ocrelizumab: "The precise mechanism by which ocrelizumab exerts its therapeutic effects in multiple sclerosis is unknown, but is presumed to involve binding to CD20, a cell surface antigen present on pre-B and mature B lymphocytes. Following cell surface binding to B lymphocytes, ocrelizumab results in antibody-dependent cellular cytolysis and complement-mediated lysis." ([DailyMed: Ocrevus (ocrelizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9da42362-3bb5-4b83-b4bb-b59fd4e55f0d), label version 2026-05-14; accessed 2026-11-19.) Based on known information, ocrelizumab is a humanized monoclonal antibody that selectively depletes CD20-expressing B cells. Its efficacy in multiple sclerosis has been shown in pivotal trials (OPERA I/II in relapsing disease and ORATORIO in primary progressive disease).

No mechanistic link between this action and HER2 positive breast carcinoma is supported by the available data. A hypothesis involving CD20+ B cells in the tumour microenvironment is conceivable, but it is speculative and unsupported here. The high score (0.9989) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The same applies to the other top-ranked predictions. These are other breast cancer subtypes (normal breast-like subtype of breast carcinoma, progesterone-receptor positive breast cancer, breast tumor luminal A or B, and progesterone-receptor negative breast cancer). None has trials or supporting literature.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for HER2-positive breast carcinoma.

Publications were retrieved only for the fourth-ranked prediction (breast tumor luminal A or B). They concern ocrelizumab in multiple sclerosis, anti-CD20 biology, secondary hypogammaglobulinemia and lupus biologics. They do not address breast tumours, so they are not listed as evidence for this indication.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004043 | Ocrevus | ocrelizumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-ocrelizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ocrevus (EMA product number EMEA/H/C/004043), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Ocrevus is indicated for the treatment of adult patients and paediatric patients aged 10 years and older with relapsing forms of multiple sclerosis (RMS) with active disease defined by clinical or imaging features (see section 5.1).
> Ocrevus is indicated for the treatment of adult patients with early primary progressive multiple sclerosis (PPMS) in terms of disease duration and level of disability, and with imaging features characteristic of inflammatory activity (see section 5.1).

Source: [Ocrevus — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ocrevus-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004043; product information updated 26/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-ocrelizumab-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified in the interaction screening. The entries reviewed include:
  - Moderate: corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone), radiopharmaceuticals and radiolabelled antibodies (iobenguane I-131, ibritumomab tiuxetan, tositumomab, samarium-153 lexidronam), and albendazole, pentamidine and levamisole.
  - Minor: zinc salts (sulfate, acetate, gluconate, chloride).

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No clinical trials or literature address HER2-positive breast carcinoma, and no mechanistic link is established.

<!-- review:begin eu-lic-20261106-ocrelizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "No clinical trials or literature address HER2-positive breast carcinoma, and no mechanistic link is established. The only EU authorization is recorded as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-ocrelizumab-1 -->

**To proceed, the following is needed:**
- Mechanism of action data, and a scientific case for how CD20+ B-cell depletion could affect HER2-positive breast cancer
- Preclinical or early clinical evidence in breast cancer
- Warnings and contraindications from the SmPC, to allow safety screening

<!-- review:begin eu-lic-20261106-ocrelizumab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Warnings and contraindications from the SmPC, to allow safety screening / Clarification of the cancelled EU authorization status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-ocrelizumab-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is recorded as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the cancelled EU authorization status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ocrevus (ocrelizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9da42362-3bb5-4b83-b4bb-b59fd4e55f0d) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ocrevus added as a quotation | Added a sourced section | [Ocrevus — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ocrevus-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

