---
layout: default
title: Serine
parent: AI Predictions (L5)
nav_order: 557
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "serine"
predicted_indications: ["familial visceral myopathy", "intestinal obstruction", "myopathic intestinal pseudoobstruction", "unclassified intestinal pseudoobstruction", "neuronal intestinal dysplasia, type B", "intestinal pseudoobstruction, neuronal, chronic idiopathic, X-linked", "exercise-induced malignant hyperthermia", "aqueous misdirection"]
description: "Serine: predicted new indication Familial visceral myopathy (evidence level L5). Approved use: Maapliv is indicated for the treatment of maple syrup urine disease (…"
---

# Serine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Serine: Familial visceral myopathy
{: .text-alpha }

## One-Sentence Summary

Serine (Maapliv) is an amino acid product originally authorized in the EU for acute decompensation episodes of maple syrup urine disease (MSUD).
The TxGNN model predicts it may be effective for **familial visceral myopathy**, but **no clinical trials and no relevant publications** currently support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Familial visceral myopathy |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

<!-- review:begin eu-lic-20261201y-serine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Original Indication / Maapliv is indicated for the treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral branched-chain amino acids free (BCAA- free) formulation." The previous text was the indication of a multi-component product (Maapliv) in which Serine is only one component; the local data contain no product of this drug on its own with indication text. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201y-serine-1 -->

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Serine is a proteinogenic amino acid. Its efficacy in the original indication (MSUD acute decompensation) rests on a metabolic and nutritional role, and nothing in the data compiled for this report links that role to the predicted disease.

Familial visceral myopathy is a genetic disorder of visceral smooth muscle (for example, ACTG2-related disease). The data compiled for this report do not support a mechanistic link between serine and visceral smooth muscle dysfunction. The very high score (0.9999) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so it should be read as a hypothesis-generating signal only.

The other top-ranked predictions are also unsupported. Many are intestinal pseudo-obstruction entries that appear to be related diseases between which the model learned similarities. Literature retrieved for one of them (intestinal obstruction) matched the word "serine" in serine proteases and serine/threonine kinases such as PRSS56 and STK11, not serine as a therapy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydra… | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-serine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Maapliv (EMA product number EMEA/H/C/005557), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Maapliv is indicated for the treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral branched- chain amino acids free (BCAA- free) formulation.

Source: [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005557; product information updated 30/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-serine-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text):** the TxGNN knowledge graph (PrimeKG) lists contraindication links to several conditions. These are not drawn from the product label and need verification against the SmPC. They include:
  - Kidney and urinary disease: kidney disease, chronic kidney disease, end-stage renal failure, nephrolithiasis, nephrocalcinosis, acute urate nephropathy
  - Metabolic and endocrine disease: diabetes mellitus, diabetic ketoacidosis, hypercalcemia, phosphorus metabolism disease
  - Cardiovascular disease: heart disease, ventricular fibrillation, digitalis poisoning
  - Neuropsychiatric disease: epilepsy, psychotic and schizophrenia-spectrum disorders, anxiety disorder, substance abuse/dependence
  - Haematological disease: vitamin B12 deficiency, megaloblastic anemia
  - Other: sarcoidosis

No drug interaction data were found. Please refer to the SmPC for label-based warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone (L5), with no trials, no relevant literature, and no supported mechanism.

**To proceed, the following is needed:**
- Mechanism of action data and a plausible biological rationale linking serine to visceral smooth muscle function
- Targeted literature review that excludes serine protease and serine/threonine kinase false matches
- Label-based safety data from the EMA product information, including warnings and contraindications
- Review of dosage form and route compatibility with the proposed use (chronic, not acute, treatment)

<!-- review:begin eu-lic-20261106-serine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Review of why the authorization was cancelled, and of dosage form and route compatibility with the proposed use (chronic, not acute, treatment)" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-serine-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "of why the authorization was cancelled, and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Original Indication: «Maapliv is indicated for the treatment o» → «Not recorded in the local data» | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Maapliv added as a quotation | Added a sourced section | [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

