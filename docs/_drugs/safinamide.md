---
layout: default
title: Safinamide
parent: AI Predictions (L5)
nav_order: 545
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Safinamide: predicted new indication Rasmussen subacute encephalitis (evidence level L5). Approved use: Add-on therapy to a stable dose of levodopa (alone or with other Park…"
monitor_inn: "safinamide"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration"]
---

# Safinamide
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

## Safinamide: From Parkinson's Disease to Rasmussen Subacute Encephalitis
{: .text-alpha }

## One-Sentence Summary

Safinamide (Xadago) was originally authorized as add-on therapy to levodopa in adults with mid- to late-stage fluctuating Parkinson's disease.
The TxGNN model predicts it may be useful for **Rasmussen subacute encephalitis**, but this is a computational prediction only, with **0 clinical trials** and **0 publications** currently supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Add-on therapy to a stable dose of levodopa (alone or with other Parkinson's medicines) in adults with idiopathic Parkinson's disease who have mid- to late-stage fluctuations |
| Predicted New Indication | Rasmussen subacute encephalitis |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for safinamide: "The precise mechanism by which XADAGO exerts its therapeutic effects in PD is unknown. XADAGO is an inhibitor of monoamine oxidase B (MAO-B). Inhibition of MAO-B activity, by blocking the catabolism of dopamine, is thought to result in an increase in dopamine levels and a subsequent increase in dopaminergic activity in the brain." ([DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2), label version 2026-10-05; accessed 2026-11-19.) Safinamide is generally known as a reversible MAO-B inhibitor, and its efficacy in Parkinson's disease has been established through its marketing authorization. Any link to Rasmussen encephalitis rests on hypothesis, not on data.

One possible link is that safinamide also blocks voltage-gated sodium channels and reduces glutamate release. In theory, this could be relevant to the seizure activity and neuroinflammation-driven neuronal injury seen in Rasmussen encephalitis. This reasoning is unverified and cannot be cross-checked against a source mechanism record.

Rasmussen encephalitis is mainly an immune-mediated, progressive brain disease. Nothing in the data indicates that safinamide acts on the underlying immune process, so any benefit would at most be symptomatic.

Two other predictions were also generated, both with L5 evidence and a Hold recommendation:
- **Myelitis** (score 0.9946): A possible neuroprotective or anti-excitotoxic effect has been proposed. Myelitis covers infectious, autoimmune, and post-infectious causes, and nothing suggests safinamide addresses these.
- **PLA2G6-associated neurodegeneration** (score 0.9922): Safinamide might ease parkinsonian features, but it would not be expected to correct the underlying lipid-metabolism defect.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin eu-lic-20261106-safinamide-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The only authorization on record has a cancelled status." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-safinamide-2 -->

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002396 | Xadago | safinamide methanesulfonate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-safinamide-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Xadago (EMA product number EMEA/H/C/002396), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Xadago is indicated for the treatment of adult patients with idiopathic Parkinson’s disease (PD) as add- on therapy to a stable dose of levodopa (L-dopa) alone or in combination with other PD medicinal products in mid-to late-stage fluctuating patients.

Source: [Xadago — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/xadago-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002396; product information updated 09/02/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-safinamide-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 110 interacting drugs in total. Among the entries compiled for this report, the one rated **Major** is:
  - Bupropion (Major)

  Most of the other listed entries are rated Moderate, including:
  - Antidiabetic agents (insulins, glimepiride, chlorpropamide, acetohexamide, nateglinide, repaglinide, empagliflozin)
  - Sympathomimetic or stimulant-type agents (isometheptene, diethylpropion, phentermine)
  - Metoclopramide
  - Rosuvastatin

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no registered clinical trials and no published literature. The mechanistic link is hypothetical, and key mechanism and label safety data are missing.

**To proceed, the following is needed:**
- Mechanism of action data from DrugBank to test the proposed link
- The SmPC warnings and contraindications from the EMA website for safety screening
- A systematic literature and trial search for safinamide in Rasmussen encephalitis, including preclinical or case-level evidence
- A review of the Major interaction (bupropion) and the Moderate interactions relevant to the target population

<!-- review:begin eu-lic-20261031-safinamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A systematic literature and trial search for safinamide in Rasmussen encephalitis, including preclinical or case-level evidence / Clarification of the current EU authorization status, since the only license is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-safinamide-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the current EU authorization status, since the only license is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The only authorization on record has a cancelled status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Xadago added as a quotation | Added a sourced section | [Xadago — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/xadago-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

