---
layout: default
title: Metreleptin
parent: AI Predictions (L5)
nav_order: 403
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Metreleptin: predicted new indication Familial generalized lentiginosis (evidence level L5). Approved use: Adjunct to diet as replacement therapy for complications of leptin de…"
monitor_inn: "Metreleptin"
predicted_indications: ["familial generalized lentiginosis", "gastrocutaneous syndrome", "Moynahan syndrome", "rhabdoid tumor", "osteopathia striata-pigmentary dermopathy-white forelock syndrome", "congenital multiple café-au-lait macules-increased sister chromatid exchange syndrome", "acromelanosis", "leukonychia totalis-acanthosis-nigricans-like lesions-abnormal hair syndrome", "benign neoplasm of adrenal gland", "peripheral nerve schwannoma"]
---

# Metreleptin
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

## Metreleptin: From Lipodystrophy to Familial Generalized Lentiginosis
{: .text-alpha }

## One-Sentence Summary

Metreleptin is a leptin analogue, originally used as replacement therapy for the complications of leptin deficiency in patients with lipodystrophy.
The TxGNN model predicts it may be effective for **familial generalized lentiginosis**, but this is a computational prediction only, with **0 clinical trials** and **0 publications** currently supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Adjunct to diet as replacement therapy for complications of leptin deficiency in lipodystrophy (congenital or acquired generalised LD; familial or acquired partial LD where standard treatments have failed) |
| Predicted New Indication | Familial generalized lentiginosis |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metreleptin: "Adipocytes store lipids to meet the fuel requirements of non-adipose tissues during fasting. In patients with generalized lipodystrophy, the deficiency of adipose tissue leads to hypertriglyceridemia and ectopic deposition of fat in non-adipose tissues such as liver and muscle, contributing to metabolic abnormalities including insulin resistance. […] MYALEPT (metreleptin) for injection exerts its function by binding to and activating the human leptin receptor (ObR), which belongs to the Class I cytokine family of receptors that signals through the JAK/STAT transduction pathway." ([DailyMed: Myalept (metreleptin) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3b50bbd-140b-425c-b5ec-d4682aad62bc), label version 2024-03-25; accessed 2026-11-19.) Based on known information, metreleptin is a leptin analogue, its use in leptin-deficient lipodystrophy has been established through its marketing authorization, and mechanistically any applicability to familial generalized lentiginosis is unproven.

No link between leptin signalling and a pigmentation disorder such as lentiginosis is established in the data compiled for this report. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases (both are rare, generalized, genetic syndromes affecting skin or metabolism), not biological evidence.

The other top-ranked predictions (gastrocutaneous syndrome, Moynahan syndrome, rhabdoid tumor, osteopathia striata-pigmentary dermopathy-white forelock syndrome, acromelanosis and others) likewise have no supporting trials or literature. For rhabdoid tumor and peripheral nerve schwannoma, there is a theoretical concern: leptin can promote cell proliferation in some tumour contexts, so leptin replacement could be counterproductive.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004218 | Myalepta | Metreleptin | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-metreleptin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Myalepta (EMA product number EMEA/H/C/004218), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Myalepta is indicated as an adjunct to diet as a replacement therapy to treat the complications of leptin deficiency in lipodystrophy (LD) patients:
> • with confirmed congenital generalised LD (Berardinelli-Seip syndrome) or acquired generalised LD (Lawrence syndrome) in adults and children 2 years of age and above
> • with confirmed familial partial LD or acquired partial LD (Barraquer-Simons syndrome), in adults and children 12 years of age and above for whom standard treatments have failed to achieve adequate metabolic control.

Source: [Myalepta — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/myalepta-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004218; product information updated 12/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-metreleptin-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screening. The ones listed here are mostly rated Moderate, for example abemaciclib, fentanyl, acalabrutinib, ethinylestradiol, alfentanil, alpelisib, norethisterone, desogestrel, avapritinib, and chlorpropamide. Bortezomib is rated Minor.
- **Theoretical oncologic concern**: Leptin can promote cell growth in some tumour contexts, which matters for the tumour-type predictions (rhabdoid tumor, schwannoma, benign adrenal neoplasm).

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model (deep learning) score.

<!-- review:begin eu-lic-20261031-metreleptin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction is supported only by the TxGNN model (deep learning) score. There are no clinical trials or publications, no mechanistic link, and the only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-metreleptin-1 -->

**To proceed, the following is needed:**
- Mechanism of action data for metreleptin
- A plausible biological rationale linking leptin signalling to familial generalized lentiginosis
- Preclinical or case-level evidence
- Warnings and contraindications from the SmPC, followed by a full safety review
- Clarification of the current regulatory status in the EU

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "There are no clinical trials or publications, no mechanistic link, and the only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Myalept (metreleptin) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3b50bbd-140b-425c-b5ec-d4682aad62bc) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Myalepta added as a quotation | Added a sourced section | [Myalepta — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/myalepta-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

