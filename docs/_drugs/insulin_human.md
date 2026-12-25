---
layout: default
title: Insulin Human
parent: AI Predictions (L5)
nav_order: 329
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Insulin Human: predicted new indication Autoimmune oophoritis (evidence level L5). Approved use: Treatment of diabetes mellitus"
monitor_inn: "Insulin human"
predicted_indications: ["autoimmune oophoritis", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "pancreatic agenesis", "idiopathic localized lipodystrophy"]
---

# Insulin Human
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

## Insulin Human: From Diabetes Mellitus to Autoimmune Oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin human is a replacement hormone originally used to treat diabetes mellitus.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but this is a computational prediction only, with **0 clinical trials** and **0 publications** currently supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of diabetes mellitus |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 6 of 12) |
| Number of Authorizations | 12 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin human: "Regulation of glucose metabolism is the primary activity of insulins, including HUMULIN R U-500. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c), label version 2026-07-01; accessed 2026-11-19.) Based on known information, insulin human is a replacement hormone whose efficacy in diabetes mellitus is well established. It lowers blood glucose by replacing or supplementing the body's own insulin.

For autoimmune oophoritis, the data compiled for this report does not support a direct mechanistic link between insulin signalling and autoimmune destruction of the ovary. The high score (0.9984) reflects a model-based association, not clinical or experimental evidence, and the model's ranking alone cannot establish a therapeutic rationale.

The other top-ranked predictions show the same pattern:
- **Stiff-person spectrum disorders** (focal stiff limb syndrome, classic stiff person syndrome): The signal likely reflects the co-occurrence of anti-GAD autoimmunity and type 1 diabetes. This is a comorbidity link; insulin would treat the diabetes, not the neurological syndrome.
- **Thiamine-responsive dysfunction syndrome and pancreatic agenesis**: Insulin is relevant only for managing the accompanying diabetes. This is an extension of the original indication rather than a new repurposing finding.
- **Localized lipodystrophy and lipoatrophy** (drug-induced, centrifugal, pressure-induced, idiopathic): Localized lipodystrophy is a known adverse effect of repeated insulin injection at the same site. The association probably reflects insulin as a cause, not a treatment.
- **Opsismodysplasia**: A speculative link exists through SHIP2, a negative regulator of insulin signalling, but the direction of any effect is unknown.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin eu-lic-20261106-insulin_human-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All five authorizations are valid." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-insulin_human-1 -->

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000201 | Insuman | insulin human | Valid |
| EMEA/H/C/000424 | Actrapid | insulin human | Valid |
| EMEA/H/C/000427 | Actraphane | insulin human | Valid |
| EMEA/H/C/000428 | Mixtard | insulin human | Valid |
| EMEA/H/C/000441 | Insulatard | insulin human | Valid |
| EMEA/H/C/000442 | Protaphane | insulin human | Valid |
| EMEA/H/C/000423 | Velosulin | insulin human | Withdrawn |
| EMEA/H/C/000439 | Ultratard | insulin human | Withdrawn |
| EMEA/H/C/000440 | Monotard | insulin human | Withdrawn |
| EMEA/H/C/000588 | Exubera | insulin human | Withdrawn |
| EMEA/H/C/000761 | Insulin Human Winthrop | insulin human | Withdrawn |
| EMEA/H/C/005331 | Inpremzia | insulin human (rDNA) | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-insulin_human-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Actraphane (EMA product number EMEA/H/C/000427), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Actraphane is indicated for treatment of diabetes mellitus.

Source: [Actraphane — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/actraphane-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000427; product information updated 02/02/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-insulin_human-1 -->

## Safety Considerations

- **Drug Interactions**: An interaction screen returned 100 interacting drugs in total; 20 were available for review, almost all rated Moderate, with a few Minor. Main groups:
  - **Other antidiabetic agents** (metformin, pioglitazone, alogliptin, albiglutide): additive blood-glucose-lowering effect, with a risk of hypoglycaemia.
  - **Sympathomimetics** (epinephrine, salbutamol, phenylephrine, pseudoephedrine): may counteract the glucose-lowering effect.
  - **Corticosteroids** (hydrocortisone, systemic and topical; alclometasone, topical): may raise blood glucose, so insulin requirements can change.
  - **Estrogens** (estradiol, ethinylestradiol): may alter glucose control.
  - **Others** (acebutolol, benazepril, hydrochlorothiazide, acetazolamide, doxycycline, alpelisib, ethanol): may alter glucose control or mask or intensify hypoglycaemia. Beta-blockers such as acebutolol can mask hypoglycaemia symptoms.

- **Injection-site effects**: Localized lipodystrophy is a known adverse effect of repeated insulin injection at the same site. This matters for any plan to use insulin in this setting.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. No clinical trials or publications support insulin for autoimmune oophoritis, and no direct mechanistic link is supported by the data. The other top predictions are explained by comorbidity with diabetes or by insulin's own adverse effects, not by new therapeutic potential.

<!-- review:begin eu-lic-20261106-insulin_human-2 -->

> **Review correction (2026-11-24)**: Originally stated: "No clinical trials or publications support insulin for autoimmune oophoritis, and no direct mechanistic link is supported by the data. In addition, the drug is marketed in this country, with 5 valid licences of 5." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-insulin_human-2 -->

**To proceed, the following is needed:**
- Mechanism of action data for insulin human, to assess any link to ovarian autoimmunity
- Systematic literature and trial searches for insulin in autoimmune oophoritis
- Warnings and contraindications from the SmPC, which are currently missing
- Confirmation of the current regulatory status
- Supporting preclinical or mechanistic evidence before any clinical development

<!-- review:begin eu-lic-20261106-insulin_human-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Confirmation of the current regulatory status, since 5 of 5 licences are valid" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-insulin_human-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All five authorizations are valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "In addition, the drug is marketed in this country, with 5 valid licences of 5" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "since 5 of 5 licences are valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Actraphane added as a quotation | Added a sourced section | [Actraphane — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/actraphane-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

