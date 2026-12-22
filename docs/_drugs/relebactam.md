---
layout: default
title: Relebactam
parent: AI Predictions (L5)
nav_order: 514
drugbank_id: DB12377
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-20
description: "Relebactam: predicted new indication Hyperamylasemia (evidence level L5). Approved use: Hospital-acquired pneumonia (HAP)…"
monitor_inn: "Relebactam"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia"]
---

# Relebactam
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

## Relebactam: From Hospital-Acquired Pneumonia and Resistant Gram-Negative Infections to Hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Relebactam is a beta-lactamase inhibitor, co-formulated with imipenem/cilastatin (Recarbrio), originally used to treat hospital-acquired pneumonia and infections caused by resistant aerobic Gram-negative bacteria.
The TxGNN model predicts it may be effective for **hyperamylasemia**, but there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hospital-acquired pneumonia (HAP), including ventilator-associated pneumonia (VAP); bacteraemia associated with HAP/VAP; infections due to aerobic Gram-negative organisms in adults with limited treatment options |
| Predicted New Indication | Hyperamylasemia |
| TxGNN Prediction Score | 0.9922 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of relebactam as: Beta-lactamase SHV-1 inhibitor; Bacterial beta-lactamase TEM inhibitor; Beta-lactamase inhibitor; Carbapenem-hydrolyzing beta-lactamase KPC inhibitor ([ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, relebactam is a beta-lactamase inhibitor (acting on class A and C serine beta-lactamases) that protects imipenem from enzymatic degradation. Its efficacy therefore lies in restoring antibacterial activity against resistant Gram-negative bacteria.

No mechanistic link to hyperamylasemia has been identified. Relebactam has no known role in amylase regulation, and the high score comes from the TxGNN model (deep learning). It may reflect similarities the model learned between related diseases, not biological evidence. The other top-ranked predictions show the same pattern. Most involve haematological or immunological conditions (for example, polyclonal hyperviscosity syndrome, congenital analbuminemia), and none has a plausible mechanism or any supporting study.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004808 | Recarbrio | imipenem monohydrate; cilastatin sodium; relebactam monohydrate | Valid |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information. No warnings, contraindications, or drug interaction records were available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication, hyperamylasemia, has no clinical trials, no literature, and no plausible mechanism, so the high score is most likely a TxGNN model (deep learning) artifact.

<!-- review:begin eu-lic-20261031-relebactam-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The predicted indication, hyperamylasemia, has no clinical trials, no literature, and no plausible mechanism, so the high score is most likely a TxGNN model (deep learning) artifact. The only EU authorization has been cancelled, which further limits practical feasibility." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-relebactam-1 -->

**To proceed, the following is needed:**
- Mechanism of action data for relebactam, to allow a proper mechanistic cross-check
- Warnings and contraindications from the product information, which are required before any safety screening
- Any preclinical or clinical evidence linking relebactam to the predicted indication
- Clarification of the current regulatory pathway

<!-- review:begin eu-lic-20261106-relebactam-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the reason for the authorization cancellation and the current regulatory pathway" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-relebactam-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization has been cancelled, which further limits practical feasibility" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "the reason for the authorization cancellation and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

