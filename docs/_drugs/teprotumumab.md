---
layout: default
title: Teprotumumab
parent: AI Predictions (L5)
nav_order: 603
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Teprotumumab"
predicted_indications: ["monosomy X", "esophageal varices without bleeding", "esophageal varices with bleeding", "mixed gonadal dysgenesis", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Turner syndrome due to structural X chromosome anomalies", "mosaic monosomy X", "sex chromosome disorder of sex development", "varicose disease", "X chromosome number anomaly"]
description: "Teprotumumab: predicted new indication Monosomy X (evidence level L5). Approved use: Treatment of moderate to severe thyroid eye disease (TED)"
---

# Teprotumumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Teprotumumab: Monosomy X
{: .text-alpha }

## One-Sentence Summary

Teprotumumab is an IGF-1R-inhibiting monoclonal antibody, originally used to treat moderate to severe thyroid eye disease (TED).
The TxGNN model predicts it may be effective for **monosomy X** (Turner syndrome), but **no clinical trials and no publications** currently support this direction. The prediction rests on a network-based score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of moderate to severe thyroid eye disease (TED). |
| Predicted New Indication | Monosomy X |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for teprotumumab: "Teprotumumab-trbw's mechanism of action in patients with Thyroid Eye Disease has not been fully characterized. Teprotumumab-trbw binds to IGF-1R and blocks its activation and signaling." ([DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce), label version 2026-09-28; accessed 2026-11-19.) Based on known information, teprotumumab is an IGF-1R inhibitory monoclonal antibody. Its efficacy in thyroid eye disease relates to blocking IGF-1R signalling in orbital tissue.

For the predicted indication, the mechanistic logic is **weak and possibly counter-directional**. Turner syndrome (monosomy X) is characterised by short stature and gonadal dysgenesis. Its management typically supports growth hormone and IGF-1 signalling, whereas teprotumumab blocks IGF-1R. The high score (0.9979) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions show the same pattern. These include Turner syndrome subtypes, mosaic monosomy X, mixed gonadal dysgenesis, sex chromosome disorders, esophageal varices (with and without bleeding), varicose disease and a mitochondrial oxidative phosphorylation disorder. None has a clearly identified mechanistic link, and none has trials or literature behind it.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/006396 | Tepezza | teprotumumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-teprotumumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tepezza (EMA product number EMEA/H/C/006396), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> TEPEZZA is indicated in adults for the treatment of moderate to severe thyroid eye disease (TED).

Source: [Tepezza — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tepezza-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/006396; product information updated 25/03/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-teprotumumab-1 -->

## Safety Considerations

- **Drug Interactions**: 45 interactions were identified in total, all of the examined entries rated Moderate. They are mainly with glucose-lowering drugs, which fits the known risk of hyperglycaemia with this drug class. Examples include:
  - Metformin, pioglitazone, glimepiride, glipizide, glyburide
  - Insulin human
  - Canagliflozin, dapagliflozin, empagliflozin
  - Semaglutide, dulaglutide, exenatide
  - Saxagliptin, linagliptin, alogliptin
- **Other considerations**: Hearing impairment and hyperglycaemia are noted as adverse effects of concern for an intravenous biologic. This weighs against use in chronic, non-lethal conditions.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a network score, with no trials or publications. IGF-1R blockade runs counter to the growth-promoting approach used in Turner syndrome.

**To proceed, the following is needed:**
- Mechanism of action data to allow a proper mechanistic-link analysis
- The EU product information (warnings and contraindications) for safety screening
- Preclinical or mechanistic evidence that IGF-1R inhibition could benefit, and not harm, patients with Turner syndrome
- A literature and trial search specific to the predicted indication

<!-- review:begin eu-lic-20261106-teprotumumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A literature and trial search specific to the predicted indication / Clarification of the reason for the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-teprotumumab-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the reason for the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tepezza added as a quotation | Added a sourced section | [Tepezza — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tepezza-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

