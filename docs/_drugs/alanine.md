---
layout: default
title: Alanine
parent: AI Predictions (L5)
nav_order: 29
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Alanine: predicted new indication Gastroparesis (evidence level L5). Approved use: Maple syrup urine disease (MSUD) presenting with an acute decompensat…"
monitor_inn: "alanine"
predicted_indications: ["gastroparesis (disease)"]
---

# Alanine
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

## Alanine: From Maple Syrup Urine Disease (Acute Decompensation) to Gastroparesis
{: .text-alpha }

## One-Sentence Summary

Alanine (marketed as Maapliv) was originally authorized in the EU for acute decompensation episodes of maple syrup urine disease (MSUD).
The TxGNN model predicts it may be effective for **gastroparesis**, but **no clinical trials** and only **3 indirectly related publications** are available, so this prediction rests on computation alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral or enteral BCAA-free formulation |
| Predicted New Indication | Gastroparesis |
| TxGNN Prediction Score | 0.9937 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Alanine is a non-essential amino acid that takes part in the glucose-alanine cycle and gluconeogenesis. Its authorized use in MSUD is as part of parenteral amino acid nutrition during metabolic crisis.

No credible mechanistic link between alanine and gastric motility has been established. The very high prediction score (0.9937) is a purely computational output. Without known pharmacology to cross-check it, any connection to gastroparesis remains speculative.

The three retrieved publications cover gastrointestinal and hepatic complications of kidney disease, diabetic hepatosclerosis, and glycogen hepatopathy in type 1 diabetes. They mention gastroparesis only as a comorbidity or background context. None of them tests alanine as a treatment.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10926110](https://pubmed.ncbi.nlm.nih.gov/10926110/) | 2000 | Review | Advances in Renal Replacement Therapy | Gastrointestinal and liver disorders in end-stage renal disease and transplant recipients; gastroparesis is more common in chronic renal failure. Alanine is not studied. |
| [26315331](https://pubmed.ncbi.nlm.nih.gov/26315331/) | 2016 | Review | Diabetic Medicine | Diabetic hepatosclerosis as a possible microvascular complication of diabetes. Not related to alanine treatment. |
| [33763324](https://pubmed.ncbi.nlm.nih.gov/33763324/) | 2021 | Case report/Review | Cureus | Glycogen hepatopathy in a type 1 diabetic patient whose history included gastroparesis. Gastroparesis appears only as a comorbidity. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydra… | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-alanine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Maapliv (EMA product number EMEA/H/C/005557), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Maapliv is indicated for the treatment of maple syrup urine disease (MSUD) presenting with an acute decompensation episode in patients from birth who are not eligible for an oral and enteral branched- chain amino acids free (BCAA- free) formulation.

Source: [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005557; product information updated 30/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-alanine-1 -->

## Safety Considerations

Disease associations in the knowledge graph (not label text) suggest possible contraindications or cautions in these areas:
- **Kidney disease**: chronic kidney disease, chronic renal failure, end-stage renal failure, nephrolithiasis, nephrocalcinosis, acute urate nephropathy
- **Cardiovascular disease**: heart disease, digitalis poisoning, ventricular fibrillation
- **Calcium and phosphorus disorders**: hypercalcemia, humoral hypercalcemia of malignancy, sarcoidosis, phosphorus metabolism disease
- **Amino acid metabolism disorders**: phenylketonuria and other disorders of phenylalanine metabolism

No drug interaction records were found. Please refer to the SmPC for label-based warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN score (L5). There are no clinical trials, no mechanistic rationale, and the retrieved literature does not address alanine for gastroparesis.

<!-- review:begin eu-lic-20261031-alanine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials, no mechanistic rationale, and the retrieved literature does not address alanine for gastroparesis. The only EU authorization has been cancelled, so there is no currently marketed product to build on." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-alanine-1 -->

**To proceed, the following is needed:**
- Mechanism of action data to assess any plausible link to gastric motility
- Targeted literature searches for alanine or amino acid therapy in gastroparesis, plus preclinical studies if none exist
- The SmPC warnings and contraindications, which are needed before any safety screening
- Review of the knowledge-graph contraindications, especially renal and cardiac conditions, since gastroparesis patients often have diabetes and kidney disease
- Clarification of route and formulation, since the original product was parenteral and its suitability for gastroparesis is unknown

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization has been cancelled, so there is no currently marketed product to build on" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Maapliv added as a quotation | Added a sourced section | [Maapliv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/maapliv-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

