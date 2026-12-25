---
layout: default
title: Ranolazine
parent: AI Predictions (L5)
nav_order: 508
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "Ranolazine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
description: "Ranolazine: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Ranexa is indicated as add-on therapy for the symptomatic treatment o…"
---

# Ranolazine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Ranolazine: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Ranolazine is an add-on anti-anginal medicine, originally used for the symptomatic treatment of stable angina pectoris.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis**,
but there are currently **0 clinical trials** and **0 publications** supporting this prediction, so it rests on the computational prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Ranexa is indicated as add-on therapy for the symptomatic treatment of patients with stable angina pectoris who are inadequately controlled or intolerant to first-line anti-anginal therapies (such as beta-blockers and / or calcium antagonists). |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ranolazine: "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e), label version 2025-01-29; accessed 2026-11-19.) Ranolazine is generally known as a late sodium current inhibitor, and its efficacy in stable angina has been established. That mechanism, however, has no established link to nephrogenic syndrome of inappropriate antidiuresis.

This condition is driven by gain-of-function variants of the vasopressin V2 receptor (AVPR2), which is a renal water-handling problem. It differs fundamentally from angina, a cardiac ischaemic condition. The high TxGNN score is a TxGNN model (deep learning) prediction only. No mechanistic rationale is supported by the available data, and the prediction should be treated as a hypothesis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for nephrogenic syndrome of inappropriate antidiuresis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000805 | Ranexa | ranolazine | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-ranolazine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ranexa (previously Latixa) (EMA product number EMEA/H/C/000805), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Ranexa is indicated in adults as add-on therapy for the symptomatic treatment of patients with stable angina pectoris who are inadequately controlled or intolerant to first-line antianginal therapies (such as beta-blockers and/or calcium antagonists).

Source: [Ranexa (previously Latixa) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ranexa-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000805; product information updated 10/04/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-ranolazine-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: Long QT syndrome, familial long QT syndrome, torsades de pointes, kidney disease, pyoureter, cirrhosis of liver. These relationships come from the TxGNN knowledge graph and should be confirmed against the SmPC. The kidney disease signal is especially relevant, as the predicted indication is a renal condition.
- **Drug Interactions**: 100 interactions were identified in total; the first 20 returned are summarised here.
  - **Major**: aprepitant, dexamethasone, clarithromycin, dolasetron, eliglustat
  - **Moderate**: famotidine, metformin, loperamide, bisacodyl, budesonide (including nasal), canagliflozin, dapagliflozin, empagliflozin, picosulfuric acid, polyethylene glycol (3350 with electrolytes), sodium sulfate
  - **Minor**: bupropion, lorcaserin, cimetidine

Please refer to the SmPC for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN score (L5), with no clinical trials or literature and no plausible mechanistic link between late sodium current inhibition and AVPR2 gain-of-function.

<!-- review:begin eu-lic-20261031-ranolazine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction is supported only by the TxGNN score (L5), with no clinical trials or literature and no plausible mechanistic link between late sodium current inhibition and AVPR2 gain-of-function. In addition, the only EU authorization has been cancelled, and the knowledge graph flags kidney disease as a contraindication." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-ranolazine-1 -->

**To proceed, the following is needed:**
- Mechanism of action data (for example from DrugBank) and a mechanistic analysis relevant to V2 receptor signalling
- Warnings and contraindications from the SmPC, including renal safety
- Preclinical or in vitro evidence showing an effect on renal water handling or the AVPR2 pathway
- A literature and trial search specific to this condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization has been cancelled, and the knowledge graph flags kidney disease as a contraindication" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ranexa (previously Latixa) added as a quotation | Added a sourced section | [Ranexa (previously Latixa) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ranexa-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

