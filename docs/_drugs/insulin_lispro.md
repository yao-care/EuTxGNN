---
layout: default
title: Insulin Lispro
parent: AI Predictions (L5)
nav_order: 330
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Insulin Lispro: predicted new indication Autoimmune oophoritis (evidence level L5). Approved use: Treatment of adults and children with diabetes mellitus who require i…"
monitor_inn: "Insulin lispro"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "pancreatic agenesis", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
---

# Insulin Lispro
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

## Insulin Lispro: From Diabetes Mellitus to Autoimmune Oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin lispro is a rapid-acting insulin analog, originally used to treat diabetes mellitus in adults and children who need insulin to maintain normal glucose control.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but **no clinical trials and no publications** currently support this prediction, so it rests on a computational signal alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of adults and children with diabetes mellitus who require insulin for the maintenance of normal glucose homeostasis, and initial stabilisation of diabetes mellitus |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 5 of 6) |
| Number of Authorizations | 6 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin lispro: "Regulation of glucose metabolism is the primary activity of insulins and insulin analogs, including insulin lispro products. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0), label version 2026-09-03; accessed 2026-11-19.) Based on general knowledge, insulin lispro is a rapid-acting insulin analog that acts on the insulin receptor to lower blood glucose. Its efficacy in diabetes mellitus is well established.

Autoimmune oophoritis is an immune-mediated disorder of the ovary. It often occurs within autoimmune polyglandular syndromes, which can also include type 1 diabetes. The link between the two conditions is therefore a **comorbidity association**, not a therapeutic rationale. Insulin lispro has no known action on the autoimmune process in the ovary.

The high TxGNN score (0.9978) reflects a computational network association only. There is no mechanistic or clinical evidence that the drug would treat autoimmune oophoritis.

Other top-ranked predictions show a similar pattern. Several are conditions that co-occur with diabetes (thiamine-responsive dysfunction syndrome, stiff person syndrome, pancreatic agenesis), where insulin would only treat the diabetic component. Others are localized lipodystrophies, which insulin injections can themselves cause.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for autoimmune oophoritis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000088 | Humalog | insulin lispro | Valid |
| EMEA/H/C/000393 | Liprolog | insulin lispro | Valid |
| EMEA/H/C/004303 | Insulin lispro Sanofi | insulin lispro | Valid |
| EMEA/H/C/005037 | Lyumjev | insulin lispro | Valid |
| EMEA/H/C/006158 | Bysumlog | insulin lispro | Valid |
| EMEA/H/C/000143 | Liprolog | insulin lispro | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-insulin_lispro-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Bysumlog (EMA product number EMEA/H/C/006158), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> For the treatment of adults and children with diabetes mellitus who require insulin for the maintenance of normal glucose homeostasis. Bysumlog is also indicated for the initial stabilisation of diabetes mellitus.

Source: [Bysumlog — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/bysumlog-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/006158; product information updated 02/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-insulin_lispro-1 -->

## Safety Considerations

- **Drug Interactions**: An interaction screen returned 100 interacting drugs. Most of those listed are of moderate severity, and a few are minor. Main examples include:
  - Beta-agonists and sympathomimetics: epinephrine, salbutamol, formoterol, phenylephrine, pseudoephedrine
  - Other glucose-lowering drugs: metformin, alogliptin, albiglutide
  - Beta-blocker: acebutolol
  - Hormonal agents: estradiol, ethinylestradiol, levonorgestrel, hydrocortisone
  - Others: hydrochlorothiazide, acetazolamide, doxycycline, alpelisib, ethanol

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature (Evidence Level L5). The link between insulin lispro and autoimmune oophoritis is a comorbidity association rather than a plausible treatment effect. 

<!-- review:begin eu-lic-20261106-insulin_lispro-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The drug is marketed, with all 4 of 4 EU authorizations valid." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-insulin_lispro-1 -->

**To proceed, the following is needed:**
- Mechanism of action data and a credible biological rationale for insulin lispro in autoimmune oophoritis
- Preclinical or clinical evidence specific to this indication
- Safety information from the SmPC (warnings and contraindications), which is not available in the data compiled for this report
- Clarification of the current EU regulatory status
- Review of other predicted indications. Pancreatic agenesis is the only one with any literature, but it is indirect and amounts to standard insulin replacement rather than repurposing.

<!-- review:begin eu-lic-20261106-insulin_lispro-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Clarification of the current EU regulatory status: the drug is marketed, with 4 of 4 licenses valid" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-insulin_lispro-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "with all 4 of 4 EU authorizations valid" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Removed: "with 4 of 4 licenses valid" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Bysumlog added as a quotation | Added a sourced section | [Bysumlog — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/bysumlog-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

