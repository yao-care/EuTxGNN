---
layout: default
title: Threonine
parent: AI Predictions (L5)
nav_order: 610
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Threonine: predicted new indication gastroparesis (evidence level L5). Approved use: Treatment of maple syrup urine disease (MSUD) presenting with an acut…"
monitor_inn: "threonine"
predicted_indications: ["gastroparesis (disease)"]
---

# Threonine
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

## Threonine: Predicted New Indication Gastroparesis
{: .text-alpha }

## One-Sentence Summary

Threonine is an amino acid, formulated as Maapliv, and was originally authorised in the EU for acute decompensation episodes of maple syrup urine disease (MSUD).
The TxGNN model predicts it may be useful for **gastroparesis**, but **no clinical trials and no publications** currently support this direction, so it rests on a computational prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral or enteral BCAA-free formulation |
| Predicted New Indication | Gastroparesis |
| TxGNN Prediction Score | 0.9932 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, threonine is an essential amino acid. Its approved use in MSUD is as part of a parenteral amino acid supply for patients who cannot take oral or enteral BCAA-free formulations. That is a metabolic and nutritional indication, not a gastrointestinal one.

A possible but unverified link is that threonine is a precursor of glycine and serine and a major component of intestinal mucins. In theory this could relate to gut mucosal integrity or to neurotransmitter pathways involved in gastric motility. Nothing in the data compiled for this report confirms a role in gastroparesis, so this link is speculative.

The original and predicted indications are mechanistically distant: one is an inborn error of branched-chain amino acid metabolism, the other a disorder of delayed gastric emptying. The high TxGNN score (0.9932) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as clinical evidence.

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

<!-- review:begin eu-lsmpc-20261225-threonine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Maapliv (EMA product number EMEA/H/C/005557), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Maapliv is indicated for the treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral branched- chain amino acids free (BCAA- free) formulation.

Source: [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005557; product information updated 30/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-threonine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals**: The TxGNN knowledge graph (PrimeKG) links threonine with contraindications in **phenylketonuria** and **disorders of phenylalanine metabolism**. These come from graph relationships, not from label text, and should be verified against the SmPC.

Please refer to the SmPC for the remaining safety information, including warnings and drug interactions. No interaction records were found for this drug.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials, no literature, and no mechanism data linking threonine to gastroparesis.

<!-- review:begin eu-lic-20261031-threonine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials, no literature, and no mechanism data linking threonine to gastroparesis. The only EU authorisation is cancelled, and the label safety information has not been reviewed." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-threonine-1 -->

**To proceed, the following is needed:**
- Label warnings and contraindications from the EMA documentation, which is needed before any safety screening
- Mechanism of action data for threonine, and a plausible mechanistic rationale for gastric motility
- A literature search and a trial registry search for threonine or amino acid supplementation in gastroparesis or related motility disorders
- Verification of the knowledge-graph contraindications (phenylketonuria, phenylalanine metabolism disorders)
- An assessment of route and formulation compatibility, since the approved product is for acute use and the route required for gastroparesis is undetermined

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorisation is cancelled, and the label safety information has not been reviewed" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Maapliv added as a quotation | Added a sourced section | [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

