---
layout: default
title: Insulin Degludec
parent: AI Predictions (L5)
nav_order: 325
evidence_level: L5
indication_count: 5
monitor_inn: "Insulin degludec"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome"]
last_modified_at: 2026-12-25
description: "Insulin Degludec: predicted new indication autoimmune oophoritis (evidence level L5). Approved use: Treatment of diabetes mellitus in adults"
---

# Insulin Degludec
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

## Insulin degludec: long-acting basal insulin analogue → autoimmune oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin degludec is a long-acting basal insulin analogue that has been authorised in the European Union (current status: see the Quick Overview and the table under EU Market Information).
The TxGNN model predicts it may be relevant to **autoimmune oophoritis**, with a score of **0.9923**.
**No clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

<!-- review:begin eu-lic-20261201e-insulin_degludec-1 -->

> **Review correction (2026-12-01)**: Originally stated: "that is marketed in the European Union." The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-insulin_degludec-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of diabetes mellitus in adults. |
| Predicted New Indication | autoimmune oophoritis |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin degludec: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), label version 2024-02-22; accessed 2026-11-19.) Insulin degludec is a basal insulin analogue that acts through insulin receptor signaling. Insulin signaling is physiologically active in the ovary.

Autoimmune oophoritis is autoimmune damage to the ovary. No clear mechanistic link connects this condition to insulin degludec, and there is no rationale for using it as a treatment. The high score is a computational prediction only. Without trials, literature, or a mechanistic argument, the prediction should be treated as a hypothesis, not as a treatment signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002498 | Tresiba | insulin degludec | Valid |
| EMEA/H/C/002499 | Ryzodeg | insulin aspart; insulin degludec | Valid |
| EMEA/H/C/002647 | Xultophy | insulin degludec; liraglutide | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-insulin_degludec-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tresiba (EMA product number EMEA/H/C/002498), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of diabetes mellitus in adults, adolescents and children from the age of 1 year.

Source: [Tresiba — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tresiba-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002498; product information updated 27/06/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-insulin_degludec-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interacting drugs. Most of those listed are of moderate severity, and a few are minor. Examples:
  - Moderate: metformin, pioglitazone, alogliptin, albiglutide, hydrochlorothiazide, acebutolol, salbutamol, formoterol, epinephrine, phenylephrine, pseudoephedrine, estradiol, levonorgestrel, norethisterone, hydrocortisone, doxycycline, alpelisib, ethanol.
  - Minor: topical hydrocortisone, topical alclometasone.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score (0.9923). No clinical trials or publications address autoimmune oophoritis, and there is no plausible mechanistic rationale for insulin degludec in this condition. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data and a testable mechanistic hypothesis linking insulin signaling to autoimmune ovarian damage
- Preclinical or observational studies directly addressing autoimmune oophoritis
- Warnings and contraindications from the SmPC for safety screening
- Assessment of route and formulation compatibility with the proposed use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-01 | "that is marketed in the European Union." → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tresiba added as a quotation | Added a sourced section | [Tresiba — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tresiba-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

