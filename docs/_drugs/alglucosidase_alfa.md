---
layout: default
title: Alglucosidase Alfa
parent: AI Predictions (L5)
nav_order: 36
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Alglucosidase Alfa: predicted new indication Adult polyglucosan body disease (evidence level L5). Approved use: Long-term enzyme-replacement therapy (ERT) in patients with a confirm…"
monitor_inn: "Alglucosidase alfa"
predicted_indications: ["adult polyglucosan body disease", "congenital entropion", "congenital ectropion", "congenital Horner syndrome (disease)", "ptosis-vocal cord paralysis syndrome", "camptodactyly, myopia, and fibrosis of the medial rectus muscle of eye", "epiblepharon", "ptosis-strabismus-ectopic pupils syndrome"]
---

# Alglucosidase Alfa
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

## Alglucosidase alfa: From Pompe Disease to Adult Polyglucosan Body Disease
{: .text-alpha }

## One-Sentence Summary

Alglucosidase alfa is a recombinant enzyme used for long-term enzyme-replacement therapy in Pompe disease (acid alpha-glucosidase deficiency).
The TxGNN model predicts it may be effective for **adult polyglucosan body disease**,
but **no clinical trials and no publications** currently support this prediction, so it is a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Long-term enzyme-replacement therapy (ERT) in patients with a confirmed diagnosis of Pompe disease (acid alpha-glucosidase deficiency). Evidence of efficacy is limited in late-onset Pompe disease. |
| Predicted New Indication | Adult polyglucosan body disease |
| TxGNN Prediction Score | 0.9947 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for alglucosidase alfa: "Pompe disease (acid maltase deficiency, glycogen storage disease type II, GSD II, glycogenosis type II) is an inherited disorder of glycogen metabolism caused by the absence or marked deficiency of the lysosomal enzyme GAA. Alglucosidase alfa provides an exogenous source of GAA." ([DailyMed: Lumizyme (alglucosidase alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6bfbc45-2d34-439e-8aad-59ee2d53d4df), label version 2025-01-10; accessed 2026-11-19.) Based on known information, alglucosidase alfa is a recombinant human acid alpha-glucosidase (GAA) that breaks down glycogen inside lysosomes. Its efficacy in Pompe disease, where this enzyme is missing, is the basis of its approval.

Adult polyglucosan body disease (APBD) is caused by deficiency of the glycogen branching enzyme (GBE1). This leads to buildup of poorly branched polyglucosan in the cytoplasm of neurons and other cells. The only link to Pompe disease is that both involve glycogen metabolism.

This link is weak for two reasons. First, the enzyme works in lysosomes, whereas polyglucosan accumulates in the cytosol. Second, the recombinant enzyme penetrates the blood-brain barrier poorly, which limits access to the affected neural tissue. The high score is a computational prediction and has no clinical or literature support in the data compiled for this report.

Other top-ranked predictions include two glycogen storage disease type IV forms (congenital neuromuscular and fatal perinatal neuromuscular), which share the same cytosolic GBE1 problem. The remaining predictions are eyelid and ocular malformations and rare syndromes (such as congenital entropion, congenital ectropion, congenital Horner syndrome, epiblepharon). These have no plausible mechanistic link and likely reflect network-level artifacts of the model.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000636 | Myozyme | alglucosidase alfa | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-alglucosidase_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Myozyme (EMA product number EMEA/H/C/000636), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Myozyme is indicated for long-term enzyme replacement therapy (ERT) in patients with a confirmed diagnosis of Pompe disease (acid α-glucosidase deficiency).
> Myozyme is indicated in adults and paediatric patients of all ages.

Source: [Myozyme — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/myozyme-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000636; product information updated 16/08/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-alglucosidase_alfa-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials or publications, and the biology argues against it: the enzyme acts in lysosomes, the disease defect is cytosolic, and brain penetration is poor.

<!-- review:begin eu-lic-20261031-alglucosidase_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or publications, and the biology argues against it: the enzyme acts in lysosomes, the disease defect is cytosolic, and brain penetration is poor. The only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-alglucosidase_alfa-1 -->

**To proceed, the following is needed:**
- Safety information (warnings and contraindications) from the SmPC or package insert
- Mechanism of action data, to allow a proper mechanistic analysis
- Preclinical evidence on whether lysosomal GAA can reduce cytosolic polyglucosan, including delivery to neural tissue
- Review of the existing literature on enzyme replacement in glycogen branching enzyme deficiency

<!-- review:begin eu-lic-20261031-alglucosidase_alfa-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Review of the existing literature on enzyme replacement in glycogen branching enzyme deficiency / Clarification of the regulatory situation, given that the only EU authorization is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-alglucosidase_alfa-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the regulatory situation, given that the only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lumizyme (alglucosidase alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6bfbc45-2d34-439e-8aad-59ee2d53d4df) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Myozyme added as a quotation | Added a sourced section | [Myozyme — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/myozyme-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

