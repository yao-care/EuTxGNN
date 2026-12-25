---
layout: default
title: Raloxifene
parent: AI Predictions (L5)
nav_order: 504
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Raloxifene: predicted new indication duodenal ulcer (disease) (evidence level L5). Approved use: Treatment and prevention of osteoporosis in postmenopausal women"
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
---

# Raloxifene
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Raloxifene: From Postmenopausal Osteoporosis to duodenal ulcer (disease)
{: .text-alpha }

## One-Sentence Summary

Raloxifene is a selective estrogen receptor modulator (SERM), originally used to treat and prevent osteoporosis in postmenopausal women.
The TxGNN model predicts it may be effective for **duodenal ulcer**, but this is a model prediction only, with **0 clinical trials** and **0 publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment and prevention of osteoporosis in postmenopausal women |
| Predicted New Indication | Duodenal ulcer |
| TxGNN Prediction Score | 0.9972 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 3) |
| Number of Authorizations | 3 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for raloxifene: "Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)." ([DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9), label version 2026-02-11; accessed 2026-11-19.) Based on known information, raloxifene is a selective estrogen receptor modulator that acts on bone and breast tissue. Its efficacy in postmenopausal osteoporosis is established, with a significant reduction in vertebral fractures (but not hip fractures).

No clear mechanistic link to duodenal ulcer can be established from the data compiled for this report. Duodenal ulcer is driven mainly by acid secretion, *H. pylori* infection and weakened mucosal defence, and none of these is a known target of estrogen receptor modulation. The very high TxGNN score (0.9972) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Several other predicted conditions with similar scores (duodenal obstruction, 0.9964; duodenogastric reflux, 0.9959) appear to share this pattern, which suggests an artifact.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for duodenal ulcer.

<!-- review:begin eu-lic-20261106-raloxifene-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All three authorizations are valid, and the drug is marketed." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-raloxifene-1 -->

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000184 | Evista | raloxifene hydrochloride | Valid |
| EMEA/H/C/001075 | Raloxifene Teva | raloxifene hydrochloride | Valid |
| EMEA/H/C/000185 | Optruma | raloxifene hydrochloride | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-raloxifene-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Evista (EMA product number EMEA/H/C/000184), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Evista is indicated for the treatment and prevention of osteoporosis in postmenopausal women. A significant reduction in the incidence of vertebral, but not hip fractures has been demonstrated.

Source: [Evista — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/evista-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000184; product information updated 01/04/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-raloxifene-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (disease-drug links in the TxGNN knowledge graph, not label text): hypertensive disorder, hypertension, liver disease, gallbladder disease, atrial fibrillation, hypertriglyceridemia, thrombophlebitis, coronary artery disease, stroke disorder, cerebrovascular disorder, cerebral infarction, pulmonary embolism, retinal artery occlusion, thrombophilia, impaired renal function, transient ischemic attack, vertebrobasilar insufficiency, antiphospholipid syndrome. Many of these are thromboembolic or cardiovascular conditions, consistent with the known venous thromboembolism risk of raloxifene.
- **Drug Interactions**: The interaction screen returned 100 interacting drugs, and the severity level is not classified for any of them. Examples include calcitriol, pantoprazole, omeprazole, lansoprazole, glimepiride, metformin, simvastatin, doxycycline, tetracycline, morphine and sucralfate. Note that proton pump inhibitors and sucralfate are commonly used in duodenal ulcer, so any real co-use would need review.
- **Reproductive safety**: Animal studies (rats and rabbits) were conducted on developmental toxicity. Raloxifene is intended for postmenopausal women and is not appropriate in pregnancy.

Please refer to the SmPC for the full warnings and contraindications, as label-level data were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a TxGNN model (deep learning) score, with no clinical trials, no literature and no plausible mechanistic link to duodenal ulcer. The other nine predicted indications are likewise L5 and are at best loosely linked, for example lipid disorders. The closest, pregnancy-associated osteoporosis, applies to a population in which raloxifene is not suitable.

<!-- review:begin eu-lic-20261106-raloxifene-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction is supported only by a TxGNN model (deep learning) score, with no clinical trials, no literature and no plausible mechanistic link to duodenal ulcer. The product is marketed, with 3 valid licences out of 3." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-raloxifene-2 -->

**To proceed, the following is needed:**
- Mechanism of action data for raloxifene (currently missing) and a defined biological rationale for duodenal ulcer
- Label warnings and contraindications from the EMA package insert
- Preclinical or observational evidence of effect in duodenal ulcer or related gastric mucosal models
- A benefit-risk review, given the thromboembolic and cardiovascular safety signals

<!-- review:begin eu-lic-20261106-raloxifene-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Preclinical or observational evidence of effect in duodenal ulcer or related gastric mucosal models / Clarification of the cancelled EU status, including whether other marketing routes exist" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-raloxifene-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All three authorizations are valid, and the drug is marketed" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The product is marketed, with 3 valid licences out of 3" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the cancelled EU status, including whether other marketing routes exist" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Evista added as a quotation | Added a sourced section | [Evista — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/evista-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

