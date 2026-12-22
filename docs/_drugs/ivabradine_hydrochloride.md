---
layout: default
title: Ivabradine Hydrochloride
parent: AI Predictions (L5)
nav_order: 358
evidence_level: L5
indication_count: 6
drugbank_id: DB09083
monitor_inn: "Ivabradine"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-22
description: "Ivabradine Hydrochloride: predicted new indication Hypertrichosis (disease) (evidence level L5). Approved use: Symptomatic treatment of chronic stable angina pectoris Ivabradine is…"
---

# Ivabradine Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Ivabradine Hydrochloride: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Ivabradine hydrochloride is a selective If (funny current) inhibitor with established cardiovascular applications in heart rate reduction.
The TxGNN model has **not generated any repurposing predictions** for this compound in the current Evidence Pack, and critical data gaps — including missing DrugBank ID, mechanism of action, and regulatory records — prevent a complete evaluation from being conducted.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Symptomatic treatment of chronic stable angina pectoris Ivabradine is indicated for the symptomatic treatment of chronic stable angina pectoris in coronary artery disease adults with normal sinus rhythm and heart rate ? 70 bpm. Ivabradine is indicated : in adults unable to tolerate or with a contrai |
| EU Market Status | Marketed (valid licences: 5 of 6) |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 (no clinical evidence; no predictions available) |
| Taiwan Market Status | Not marketed (Not marketed) |
| Number of Authorizations | 6 (valid: 5) |
| Recommended Decision | Hold |

---

## Why No Prediction is Available

According to the Mechanism of Action section of the US FDA-approved prescribing information for ivabradine hydrochloride: "Corlanor blocks the hyperpolarization-activated cyclic nucleotide-gated (HCN) channel responsible for the cardiac pacemaker I f current, which regulates heart rate. In clinical electrophysiology studies, the cardiac effects were most pronounced in the sinoatrial (SA) node, but prolongation of the AH interval has occurred as has PR interval prolongation." ([DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d), label version 2026-11-09; accessed 2026-12-22.) Based on the drug name alone, ivabradine hydrochloride is known to be a selective inhibitor of the sinoatrial node If channel, reducing heart rate without affecting myocardial contractility — a mechanism relevant to cardiovascular conditions. However, because no DrugBank ID was resolved and `predicted_indications` is empty, the TxGNN model could not produce repurposing candidates for this compound.

Without predicted indications, there is no repurposing hypothesis to evaluate, and no mechanistic link to a new indication can be reasonably assessed at this stage.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000597 | Procoralan | ivabradine hydrochloride | Valid |
| EMEA/H/C/000598 | Corlentor | ivabradine hydrochloride | Valid |
| EMEA/H/C/004117 | Ivabradine Zentiva | ivabradine hydrochloride | Valid |
| EMEA/H/C/004187 | Ivabradine Anpharm | ivabradine | Valid |
| EMEA/H/C/004241 | Ivabradine Accord | ivabradine hydrochloride | Valid |
| EMEA/H/C/004217 | Ivabradine JensonR | ivabradine hydrochloride | Withdrawn |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack for ivabradine hydrochloride contains multiple blocking data gaps — no DrugBank ID, no MOA, no TFDA regulatory records, and most critically, no TxGNN-predicted repurposing candidates. Without a predicted indication, this report cannot fulfill its primary purpose.

**To proceed, the following is needed:**
- Resolve DrugBank ID for ivabradine (or ivabradine hydrochloride as salt form) to enable TxGNN model input
- Re-run TxGNN prediction pipeline once DrugBank ID is confirmed
- Retrieve mechanism of action data from DrugBank API
- Download and parse TFDA package insert (仿單 PDF) to populate safety warnings and contraindications
- Confirm original approved indications from the regulatory source to establish baseline context

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Currently, detailed mechanism of action data is not available in this Evidence Pack" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

