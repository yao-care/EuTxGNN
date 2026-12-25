---
layout: default
title: Phenylalanine
parent: AI Predictions (L5)
nav_order: 484
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Phenylalanine: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Maple syrup urine disease (MSUD) presenting with an acute decompensat…"
monitor_inn: "phenylalanine"
predicted_indications: ["sclerosing cholangitis", "congenital prothrombin deficiency"]
---

# Phenylalanine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Phenylalanine: From Maple Syrup Urine Disease to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Phenylalanine (as the product Maapliv) was originally authorised in the EU for acute decompensation episodes of maple syrup urine disease (MSUD).
The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but there are **0 clinical trials** and only **3 tangential publications**, none of which tests phenylalanine as a treatment.
This prediction is currently a computational hypothesis only.

<!-- review:begin eu-lic-20261201y-phenylalanine-2 -->

> **Review note (2026-12-01)**: The original indication cited here is that of a multi-component product (Maapliv) in which Phenylalanine is only one component, not an approved indication of the drug itself (see the Quick Overview). Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201y-phenylalanine-2 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9943 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

<!-- review:begin eu-lic-20261201y-phenylalanine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Original Indication / Maple syrup urine disease (MSUD) presenting with an acute decompensation episode, in patients from birth who are not eligible for an oral or enteral BCAA-free formulation" The previous text was the indication of a multi-component product (Maapliv) in which Phenylalanine is only one component; the local data contain no product of this drug on its own with indication text. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201y-phenylalanine-1 -->

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Phenylalanine is an essential aromatic amino acid and a precursor of tyrosine and catecholamines. In Maapliv it is part of an amino acid formulation used for MSUD, a metabolic disorder of branched-chain amino acids.

The data compiled for this report do not establish a mechanistic link between phenylalanine and sclerosing cholangitis. The only related literature reports an association between plasma tyrosine (a phenylalanine metabolite) and fatigue in primary biliary cirrhosis and primary sclerosing cholangitis. That is an observation about a symptom, not evidence of a therapeutic effect. No plausible disease-modifying mechanism in cholestatic or fibrosing biliary disease is supported. The high TxGNN score (0.9943) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be treated as a hypothesis.

A second prediction, congenital prothrombin deficiency (score 0.9926), has no trials or literature and no identifiable mechanism. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15790420](https://pubmed.ncbi.nlm.nih.gov/15790420/) | 2005 | Cohort | BMC Gastroenterology | Relation between plasma tyrosine and fatigue in primary biliary cirrhosis and primary sclerosing cholangitis; an association with a symptom, not a treatment effect |
| [32025163](https://pubmed.ncbi.nlm.nih.gov/32025163/) | 2020 | Cohort | J Clin Exp Hepatol | Serum metabolic signature of cholangiocarcinoma in a UK cohort; biomarker study, does not test phenylalanine as a treatment |
| [2103382](https://pubmed.ncbi.nlm.nih.gov/2103382/) | 1990 | Other | J Gastroenterol Hepatol | Radioimmunoassay for a formylated chemotactic peptide (fMLP) showing enterohepatic circulation; unrelated to phenylalanine therapy |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydra… | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-phenylalanine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Maapliv (EMA product number EMEA/H/C/005557), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Maapliv is indicated for the treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral branched- chain amino acids free (BCAA- free) formulation.

Source: [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005557; product information updated 30/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-phenylalanine-1 -->

## Safety Considerations

Safety information from the product label was not available for this report; please refer to the SmPC.

- **Disease associations flagged in the knowledge graph (not label text)**: The TxGNN knowledge graph lists contraindication edges for phenylalanine with several conditions:
  - Phenylketonuria and other disorders of phenylalanine metabolism
  - Kidney disease, including chronic kidney disease, chronic renal failure and end-stage renal failure
  - Nephrolithiasis, nephrocalcinosis and acute urate nephropathy
  - Hypercalcaemia-related conditions, including sarcoidosis and humoral hypercalcaemia of malignancy
  - Phosphorus metabolism disease
  - Heart and cardiovascular disease, including ventricular fibrillation and digitalis poisoning
  - Pyoureter

These are computational associations and need verification against authoritative labelling.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score. There are no clinical trials, and the retrieved literature is tangential and does not test phenylalanine as a treatment. No mechanistic link is established.

<!-- review:begin eu-lic-20261106-phenylalanine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "No mechanistic link is established, and the EU authorisation is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-phenylalanine-1 -->

**To proceed, the following is needed:**
- Mechanism of action data (e.g. from DrugBank) and a plausible rationale for biliary disease
- Safety information from the SmPC, including the warnings and contraindications
- Preclinical or mechanistic studies of phenylalanine or its metabolites in cholestatic or fibrosing biliary disease
- Assessment of route and formulation compatibility, since the original product was an intravenous amino acid formulation for acute use
- Review of the knowledge-graph contraindication signals, especially for renal and cardiovascular patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and the EU authorisation is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Original Indication: «Maple syrup urine disease (MSUD) present» → «Not recorded in the local data» | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | note: Phenylalanine (as the product Maapliv) w | Annotated | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Maapliv added as a quotation | Added a sourced section | [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

