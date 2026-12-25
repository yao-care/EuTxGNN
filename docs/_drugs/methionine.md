---
layout: default
title: Methionine
parent: AI Predictions (L5)
nav_order: 397
evidence_level: L5
indication_count: 10
monitor_inn: "methionine"
predicted_indications: ["acne (disease)", "severe nonproliferative diabetic retinopathy", "craniostenosis cataract", "mature cataract", "diabetes mellitus type 2 associated cataract", "nuclear senile cataract", "cortical cataract", "tetanic cataract", "immature cataract", "diabetic cataract"]
last_modified_at: 2026-12-25
description: "Methionine: predicted new indication Acne (disease) (evidence level L5). Approved use: Maple syrup urine disease (MSUD) presenting with an acute decompensat…"
---

# Methionine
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

## Methionine: From Maple Syrup Urine Disease to Acne (Disease)
{: .text-alpha }

## One-Sentence Summary

Methionine (Maapliv) has been authorised in the EU (current status: see the Quick Overview and the table under EU Market Information) for acute decompensation episodes of maple syrup urine disease (MSUD) in patients who cannot use an oral or enteral BCAA-free formulation.
The TxGNN model predicts it may be effective for **acne (disease)**, but **no clinical trials** and only **2 loosely related publications** (a case report and a small cohort study) exist, and neither shows that methionine treats acne.
The prediction should be treated as a computational hypothesis rather than an evidence-backed repurposing candidate.

<!-- review:begin eu-lic-20261201e-methionine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Methionine (Maapliv) is authorised in the EU for acute" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-methionine-1 -->

<!-- review:begin eu-lic-20261201y-methionine-2 -->

> **Review note (2026-12-01)**: The original indication cited here is that of a multi-component product (Maapliv) in which Methionine is only one component, not an approved indication of the drug itself (see the Quick Overview). Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201y-methionine-2 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acne (disease) |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

<!-- review:begin eu-lic-20261201y-methionine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Original Indication / Maple syrup urine disease (MSUD) presenting with an acute decompensation episode, in patients from birth who are not eligible for an oral or enteral BCAA-free formulation" The previous text was the indication of a multi-component product (Maapliv) in which Methionine is only one component; the local data contain no product of this drug on its own with indication text. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201y-methionine-1 -->

*Note: the data compiled for this report rate the acne evidence as L4. Because no cited study directly examines methionine as a treatment for acne, the level is lowered to L5 here.*

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Methionine is an essential sulfur-containing amino acid and the precursor of homocysteine through the methionine cycle. Its efficacy in the authorised MSUD setting concerns amino acid supply in metabolic decompensation, which differs fundamentally from acne.

The only acne-related link in the data is a small study reporting elevated plasma homocysteine in patients taking isotretinoin for cystic acne. This points to an indirect connection with one-carbon metabolism. It gives no evidence that methionine supplementation improves acne, and raised homocysteine could argue against supplementation. The second retrieved paper describes an MTHFR mutation with neonatal encephalopathy, in which neonatal acne was only one of several skin findings, and it is not relevant to acne treatment.

The very high TxGNN score is a model output and is not backed by clinical data. A rationale for repurposing methionine in acne is therefore not established.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11277950](https://pubmed.ncbi.nlm.nih.gov/11277950/) | 2001 | Cohort | Int J Dermatol | Plasma homocysteine was elevated in patients on isotretinoin for cystic acne; this is a side-effect observation, not evidence of methionine benefit |
| [39357918](https://pubmed.ncbi.nlm.nih.gov/39357918/) | 2024 | Case report | BMJ Case Reports | Novel MTHFR mutation in a neonate with encephalopathy, hair loss and marfanoid features; neonatal acne was one incidental finding |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydra… | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-methionine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Maapliv (EMA product number EMEA/H/C/005557), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Maapliv is indicated for the treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral branched- chain amino acids free (BCAA- free) formulation.

Source: [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005557; product information updated 30/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-methionine-1 -->

## Safety Considerations

- **Drug Interactions** (5 recorded, mostly minor):
  - Activated charcoal: Moderate
  - Ephedrine, pseudoephedrine, mexiletine, flecainide: Minor
- **Relations recorded in the knowledge graph (not label text)**: The knowledge graph links methionine with contraindication-type relations to several conditions, including kidney disease (including chronic and end-stage renal failure), hypertension, heart disease and cardiovascular disease, diabetes mellitus and diabetic ketoacidosis, hyperlipidemia, hypercalcemia, nephrolithiasis, phenylketonuria and other disorders of phenylalanine metabolism, and ventricular fibrillation. These are graph relations only and should be checked against the official product information.

Warnings and contraindications from the product label were not available in the data compiled for this report. Please refer to the SmPC for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. No trials exist, and the two retrieved papers do not support methionine as an acne therapy. The only link, raised homocysteine during isotretinoin treatment, is indirect and could imply risk rather than benefit.

**To proceed, the following is needed:**
- Mechanism of action data for methionine
- Label warnings and contraindications from the SmPC, followed by a safety review
- Preclinical or clinical evidence that studies methionine directly in acne
- A review of homocysteine-related risk before any supplementation hypothesis is pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Methionine (Maapliv) is authorised in the EU for acute" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Original Indication: «Maple syrup urine disease (MSUD) present» → «Not recorded in the local data» | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | note: Methionine (Maapliv) has been authorised | Annotated | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Maapliv added as a quotation | Added a sourced section | [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

