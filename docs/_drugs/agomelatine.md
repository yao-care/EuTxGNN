---
layout: default
title: Agomelatine
parent: AI Predictions (L5)
nav_order: 28
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Agomelatine: predicted new indication Benign paroxysmal torticollis of infancy (evidence level L5). Approved use: Treatment of major depressive episodes in adults"
monitor_inn: "Agomelatine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "neurotic disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type", "Keppen-Lubinsky syndrome"]
---

# Agomelatine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Agomelatine: From Major Depressive Episodes to Benign Paroxysmal Torticollis of Infancy
{: .text-alpha }

## One-Sentence Summary

Agomelatine is an antidepressant originally authorised in the EU for major depressive episodes in adults.
The TxGNN model predicts it may be effective for **benign paroxysmal torticollis of infancy**,
but **no clinical trials and no publications** support this specific prediction; it rests on the computational score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of major depressive episodes in adults |
| Predicted New Indication | Benign paroxysmal torticollis of infancy |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 2) |
| Number of Authorizations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of agomelatine as: Melatonin receptor agonist; Serotonin 2c (5-HT2c) receptor antagonist ([ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, agomelatine acts as an agonist at melatonin MT1 and MT2 receptors and as an antagonist at the 5-HT2C receptor. Its efficacy in major depression is the basis of its authorisation.

Benign paroxysmal torticollis of infancy is a rare, episodic movement disorder of young children. It is related to the migraine spectrum and is linked to CACNA1A channelopathy. No mechanistic link between agomelatine and this condition is established in the data. The very high TxGNN score is a computational prediction only, and it likely reflects network proximity rather than a demonstrated biological rationale.

Use in infants would also raise major safety concerns, since the approved indication covers adults only.

For context, other top-ranked predictions are more plausible. Agoraphobia (score 0.9995) has an indirect anxiolytic rationale. Melancholia, neurotic depression and dysthymic disorder are depressive conditions that largely overlap with the original indication. None of these has agomelatine-specific trial evidence in the compiled data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000915 | Valdoxan | agomelatine | Valid |
| EMEA/H/C/000916 | Thymanax | agomelatine | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-agomelatine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Valdoxan (EMA product number EMEA/H/C/000915), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Valdoxan is indicated for the treatment of major depressive episodes in adults.

Source: [Valdoxan — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/valdoxan-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000915; product information updated 15/04/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-agomelatine-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction query returned no drug-drug interactions with graded severity. It returned only pharmacological target data: agomelatine binds 5-HT2A, 5-HT2B and 5-HT2C receptors and MT1 and MT2 melatonin receptors.

For warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical, literature or clear mechanistic support. This is a model output without actual evidence.

<!-- review:begin eu-lic-20261031-agomelatine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction has no clinical, literature or clear mechanistic support. The only authorisation has been cancelled, and use in infants raises major safety concerns." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-agomelatine-1 -->

**To proceed, the following is needed:**
- A documented mechanistic rationale linking agomelatine to this condition
- Warnings and contraindications from the SmPC, and mechanism-of-action data
- Any preclinical or clinical evidence in the target condition, plus a paediatric safety assessment
- Consider prioritising better-supported candidates (e.g. dysthymic disorder, agoraphobia) for further evaluation, which would still need agomelatine-specific evidence

<!-- review:begin eu-lic-20261106-agomelatine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Any preclinical or clinical evidence in the target condition, plus a paediatric safety assessment / Clarification of the cancelled EU authorisation status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-agomelatine-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only authorisation has been cancelled, and use in infants raises major safety concerns" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the cancelled EU authorisation status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Valdoxan added as a quotation | Added a sourced section | [Valdoxan — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/valdoxan-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

