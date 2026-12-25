---
layout: default
title: Rasburicase
parent: AI Predictions (L5)
nav_order: 510
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Rasburicase: predicted new indication Hypouricemia, renal (evidence level L5). Approved use: Treatment and prophylaxis of acute hyperuricaemia…"
monitor_inn: "Rasburicase"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "hepatoportal sclerosis", "hepatopulmonary syndrome", "idiopathic copper-associated cirrhosis", "primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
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

## Rasburicase: From Tumour Lysis-Related Hyperuricaemia to Hypouricemia, Renal
{: .text-alpha }

## One-Sentence Summary

Rasburicase is a recombinant urate oxidase, originally used to treat and prevent acute hyperuricaemia in patients with haematological malignancies at risk of tumour lysis.
The TxGNN model predicts it may be effective for **renal hypouricaemia**, but **no clinical trials and no publications** currently support this prediction.
The mechanistic review also suggests that the prediction is biologically implausible.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment and prophylaxis of acute hyperuricaemia, to prevent acute renal failure, in adults, children and adolescents (0–17 years) with haematological malignancy with a high tumour burden at risk of rapid tumour lysis or shrinkage at the start of chemotherapy |
| Predicted New Indication | Hypouricemia, renal |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rasburicase: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), label version 2026-07-30; accessed 2026-11-19.) Rasburicase is known to be a recombinant urate oxidase. It converts uric acid to allantoin, which is more soluble and easily excreted, and so it lowers serum uric acid quickly.

Renal hypouricaemia is already a condition of abnormally low serum uric acid, caused by defects in urate transporters such as URAT1 and GLUT9. Further urate lowering would be mechanistically counterproductive and could worsen the phenotype. The high TxGNN score (rank 296) therefore comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions are also weakly supported. Partial HPRT deficiency has a conceptual link to urate lowering, but rasburicase is immunogenic, which limits repeated dosing, and it does not address purine overproduction. Chronic management is already served by xanthine oxidase inhibitors. Most of the other predictions (hepatic porphyria, hepatopulmonary syndrome, portal vein and portal hypertension disorders, copper-associated cirrhosis, renal tubular acidosis, phenylalanine metabolism disorders) have no identifiable mechanistic link. Several share identical scores (0.9997), which may reflect similarities the TxGNN model (deep learning) learned between related diseases, not biological evidence.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000331 | Fasturtec | rasburicase | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-rasburicase-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Fasturtec (EMA product number EMEA/H/C/000331), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment and prophylaxis of acute hyperuricaemia, in order to prevent acute renal failure, in adults, children and adolescents (aged 0 to 17 years) with haematological malignancy with a high tumour burden and at risk of a rapid tumour lysis or shrinkage at initiation of chemotherapy.

Source: [Fasturtec — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/fasturtec-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000331; product information updated 12/08/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-rasburicase-1 -->

## Safety Considerations

- **Drug Interactions**: 13 interactions were identified in the DDI database. Two are rated **Major**: prilocaine and nitrous acid. Most of the others are rated Moderate and involve topical or ophthalmic local anaesthetics (tetracaine, lidocaine, benzocaine, cocaine, proparacaine, oxybuprocaine, cinchocaine). Idelalisib is also rated Moderate.
- **Other considerations from the mechanistic review**: Rasburicase is contraindicated in G6PD deficiency. It is immunogenic, which limits repeated dosing. It also generates hydrogen peroxide, which adds oxidative stress and is undesirable in porphyria.

Please refer to the SmPC for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported by a model score only (L5), with no clinical trials or literature. The mechanism argues against benefit, since lowering uric acid in a condition of already low uric acid could be harmful.

<!-- review:begin eu-lic-20261031-rasburicase-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The mechanism argues against benefit, since lowering uric acid in a condition of already low uric acid could be harmful. The product's only EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-rasburicase-1 -->

**To proceed, the following is needed:**
- A biological rationale that justifies the prediction, or a decision to deprioritize it because the TxGNN model (deep learning) score may only reflect learned similarities between related diseases, not biological evidence
- Mechanism of action data from DrugBank
- Warnings and contraindications from the SmPC
- Review of lower-ranked or alternative predictions, such as partial HPRT deficiency, for acute severe hyperuricaemia use only

<!-- review:begin eu-lic-20261031-rasburicase-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Review of lower-ranked or alternative predictions, such as partial HPRT deficiency, for acute severe hyperuricaemia use only / Clarification of the regulatory status, given that the only EU authorization is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-rasburicase-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The product's only EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the regulatory status, given that the only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Fasturtec added as a quotation | Added a sourced section | [Fasturtec — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/fasturtec-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

