---
layout: default
title: Tyrosine
parent: AI Predictions (L5)
nav_order: 647
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Tyrosine: predicted new indication Cauda equina syndrome (evidence level L5). Approved use: Maple syrup urine disease (MSUD) presenting with an acute decompensat…"
monitor_inn: "tyrosine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "angle-closure glaucoma", "hyperthyroidism", "postural orthostatic tachycardia syndrome", "hyperthyroxinemia", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "traumatic glaucoma", "aqueous misdirection", "neovascular glaucoma"]
---

# Tyrosine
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

## Tyrosine: From Maple Syrup Urine Disease (Acute Decompensation) to Cauda Equina Syndrome
{: .text-alpha }

## One-Sentence Summary

Tyrosine (EU product: Maapliv) was originally authorised for acute decompensation episodes of maple syrup urine disease (MSUD) in patients who cannot use an oral or enteral BCAA-free formulation.
The TxGNN model predicts it may be effective for **cauda equina syndrome**, but **no clinical trials and no publications** currently support this prediction, so it is a computational hypothesis only.

<!-- review:begin eu-lic-20261201s-tyrosine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Tyrosine (marketed in the EU as Maapliv) was originally authorised for acute decompensation episodes of maple syrup urine disease (MSUD) in patients who cannot use an oral or enteral BCAA-free formulation." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-tyrosine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral BCAA-free formulation |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Tyrosine is an amino acid and a precursor of catecholamines (dopamine, norepinephrine) and thyroid hormones. Its role in MSUD relates to nutritional and metabolic support during acute decompensation.

The data compiled for this report do not support a mechanistic link between tyrosine and cauda equina syndrome. That condition involves compression of the lumbosacral nerve roots, causing radiculopathy and bladder, bowel and sphincter dysfunction. The high TxGNN score (0.9977) is a computational prediction only. No supporting trials or literature were found, and tyrosine's role as a catecholamine precursor has no established relevance to this condition.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for cauda equina syndrome.

For context, among the other predicted indications, one trial exists for hyperthyroidism (rank 4):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06264544](https://clinicaltrials.gov/study/NCT06264544) | Not applicable | Not yet recruiting | 150 | Randomised, double-blind, placebo-controlled trial of a zinc, selenium and L-tyrosine supplement for preventing thyrotoxicosis in adults with elevated TPOAb and the SEPP1 r25191G/A polymorphism. Tyrosine is not clearly the tested agent, and no results are available. |

---

## Literature Evidence

Currently no related literature available for cauda equina syndrome.

For context, the closest items among the other predicted indications are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42812246](https://pubmed.ncbi.nlm.nih.gov/42812246/) | 2026 | Cohort | Frontiers in Medicine | Plasma amino acid alterations in early primary angle-closure glaucoma (an association study, not a treatment study) |
| [39063020](https://pubmed.ncbi.nlm.nih.gov/39063020/) | 2024 | Case report | Int J Mol Sci | Chronic fatigue syndrome responding to alpha-methyl-p-tyrosine, a tyrosine hydroxylase inhibitor with opposing pharmacology (predicted for POTS, rank 5) |
| [36848916](https://pubmed.ncbi.nlm.nih.gov/36848916/) | 2023 | Review | Lancet Diabetes Endocrinol | General review of hyperthyroidism; does not assess tyrosine efficacy |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydra… | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-tyrosine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Maapliv (EMA product number EMEA/H/C/005557), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Maapliv is indicated for the treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral branched- chain amino acids free (BCAA- free) formulation.

Source: [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005557; product information updated 30/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-tyrosine-1 -->

## Safety Considerations

Please refer to the SmPC for safety information. No drug interaction records were found, and the knowledge graph lists no contraindicated diseases for this drug.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for cauda equina syndrome rests only on a model score, with no trials, no literature and no plausible mechanism. The other top-ranked predictions (thyroid-related and glaucoma conditions) also lack tyrosine-specific evidence, and some are mechanistically counterproductive, such as supplementing a thyroid hormone precursor in hyperthyroidism.

<!-- review:begin eu-lic-20261031-tyrosine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction for cauda equina syndrome rests only on a model score, with no trials, no literature and no plausible mechanism. The only authorisation is cancelled, and safety data are missing." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-tyrosine-1 -->

**To proceed, the following is needed:**
- Safety information (warnings and contraindications) from the EMA product information
- Mechanism of action data for tyrosine
- A biological rationale linking tyrosine to cauda equina syndrome, or a review of other predicted indications for more plausible candidates
- Preclinical or exploratory clinical evidence of benefit
- Clarification of the route of administration, since the product was intended for acute use in patients who cannot take enteral formulations

<!-- review:begin eu-lic-20261106-tyrosine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of why the Maapliv authorisation was cancelled, and of the route of administration, since the product was intended for acute use in patients who cannot take enteral formulations" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-tyrosine-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only authorisation is cancelled, and safety data are missing" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "of why the Maapliv authorisation was cancelled, and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | “marketed in the EU as Maapliv” → EU product Maapliv | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Maapliv added as a quotation | Added a sourced section | [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

