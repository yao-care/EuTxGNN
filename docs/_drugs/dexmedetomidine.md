---
layout: default
title: Dexmedetomidine
parent: AI Predictions (L5)
nav_order: 188
evidence_level: L5
indication_count: 5
monitor_inn: "Dexmedetomidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-25
description: "Dexmedetomidine: predicted new indication nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: For sedation of adult intensive care unit patients requiring a sedati…"
---

# Dexmedetomidine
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

## Dexmedetomidine: α2-adrenergic agonist sedative → nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Dexmedetomidine is a selective α2-adrenergic agonist used for sedation of adult intensive care patients.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis**, with a score of **0.9960**.
No clinical trials or publications currently address this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | For sedation of adult intensive care unit patients requiring a sedation level not deeper than arousal in response to verbal stimulation (corresponding to Richmond Agitation-Sedation Scale (RASS) 0 to -3). |
| Predicted New Indication | nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dexmedetomidine: "PRECEDEX is a relatively selective centrally acting alpha 2 -adrenergic agonist with sedative properties. Alpha 2 selectivity is observed in animals following slow intravenous infusion of low and medium doses (10-300 mcg/kg)." ([DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6), label version 2026-06-17; accessed 2026-11-19.) Dexmedetomidine is known as a selective α2-adrenergic agonist with central sympatholytic and sedative effects. Alpha-2 agonists can modulate vasopressin release, which is the only mechanistic bridge to a water-balance disorder.

This bridge is weak. Nephrogenic syndrome of inappropriate antidiuresis is caused by activating mutations of the vasopressin V2 receptor (AVPR2) in the kidney. It occurs independently of vasopressin secretion, so a central sympatholytic mechanism is unlikely to be effective. The high score should therefore be read as a model output, not as pharmacological confirmation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002268 | Dexdor | Dexmedetomidine hydrochloride | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-dexmedetomidine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Dexdor (EMA product number EMEA/H/C/002268), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> For sedation of adult ICU (Intensive Care Unit) patients requiring a sedation level not deeper than arousal in response to verbal stimulation (corresponding to Richmond Agitation-Sedation Scale (RASS) 0 to -3).
> For sedation of non-intubated adult patients prior to and/or during diagnostic or surgical procedures requiring sedation, i.e. procedural/awake sedation.

Source: [Dexdor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dexdor-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002268; product information updated 28/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-dexmedetomidine-1 -->

## Safety Considerations

- **Drug Interactions**: 59 interacting drugs were identified. Those with a moderate level include morphine, liposomal morphine, opium, dronabinol, nabilone, papaverine, sibutramine, diphenoxylate, ethanol, amyl nitrite, diazoxide and phentolamine. This suggests additive sedative or blood-pressure effects, so co-administration needs monitoring. Several others (e.g. pantoprazole, lansoprazole, vancomycin, atropine, amphotericin B, potassium chloride, famotidine, ursodeoxycholic acid) have an unclassified interaction level.
- **Conditions flagged as contraindicated in the model's relation data (not label text)**: hypertensive disorder, hypertension, kidney disease, pyoureter, liver disease, gallbladder disease, diabetes mellitus, diabetic ketoacidosis, hypotensive disorder, atrioventricular block. Kidney disease is relevant to a renal target condition.

For label-based warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature, and the known pathology (a renal V2 receptor gain-of-function) does not fit a central α2-agonist mechanism. Evidence is at the model-prediction level only (L5).

**To proceed, the following is needed:**
- Mechanistic evidence that α2 agonism can affect V2 receptor-driven antidiuresis
- Preclinical or case-level data in this disease
- Mechanism of action data and SmPC-based warnings and contraindications
- Review of the renal safety profile in the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Dexdor added as a quotation | Added a sourced section | [Dexdor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dexdor-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

