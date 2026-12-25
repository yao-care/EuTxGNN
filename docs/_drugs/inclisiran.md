---
layout: default
title: Inclisiran
parent: AI Predictions (L5)
nav_order: 318
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Inclisiran: predicted new indication Potassium deficiency disease (evidence level L5). Approved use: Primary hypercholesterolaemia (heterozygous familial and non-familial…"
monitor_inn: "Inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
---

# Inclisiran
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Inclisiran: From Primary Hypercholesterolaemia to Potassium Deficiency Disease
{: .text-alpha }

## One-Sentence Summary

Inclisiran (Leqvio) is a PCSK9-targeting siRNA, originally used to lower LDL cholesterol in adults with primary hypercholesterolaemia or mixed dyslipidaemia.
The TxGNN model predicts it may be effective for **potassium deficiency disease**, but there are **0 clinical trials** and **0 publications** supporting this prediction. The evidence is model-based only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Primary hypercholesterolaemia (heterozygous familial and non-familial) or mixed dyslipidaemia, as an adjunct to diet |
| Predicted New Indication | Potassium deficiency disease |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for inclisiran: "Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9." ([DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44), label version 2026-08-19; accessed 2026-11-19.) Based on general knowledge, inclisiran is a small interfering RNA that silences PCSK9 in the liver. This increases LDL receptor availability and lowers LDL cholesterol.

No plausible mechanistic link to potassium homeostasis has been identified. Lowering LDL cholesterol has no known relationship to potassium balance. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not supported by any clinical or literature evidence, so this prediction should be treated as a hypothesis-generating signal and not as a reasonable therapeutic direction.

The other top-ranked predictions (esophageal disease, atypical coarctation of aorta, migraine disorders, esophageal malformation and ulcer, aortic malformation, Raynaud disease) show the same pattern. None has a supported mechanism or clinical evidence. The only registered trials linked to any of them are two pediatric familial hypercholesterolaemia studies attached to "aortic malformation". These most likely reflect a term-mapping artifact and do not count as evidence for that indication.

## Clinical Trial Evidence

Currently no related clinical trials registered for potassium deficiency disease.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005333 | Leqvio | inclisiran | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-inclisiran-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Leqvio (EMA product number EMEA/H/C/005333), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Leqvio is indicated in adults with primary hypercholesterolaemia (heterozygous familial and non- familial) or mixed dyslipidaemia, as an adjunct to diet, and in paediatric patients aged 12 years and older with heterozygous familial hypercholesterolaemia (HeFH):
> • in combination with a statin or statin with other lipid-lowering therapies in patients unable to reach LDL-C goals with the maximum tolerated dose of a statin, or
> • alone or in combination with other lipid-lowering therapies in patients who are statin-intolerant, or for whom a statin is contraindicated.

Source: [Leqvio — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/leqvio-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005333; product information updated 18/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-inclisiran-1 -->

## Safety Considerations

Please refer to the SmPC for safety information. No drug-interaction records were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There is no mechanistic link, no clinical trials, and no publications for potassium deficiency disease.

<!-- review:begin eu-lic-20261106-inclisiran-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There is no mechanistic link, no clinical trials, and no publications for potassium deficiency disease. The EU authorization for the original indication is also listed as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-inclisiran-1 -->

**To proceed, the following is needed:**
- Verified mechanism of action data for inclisiran from DrugBank
- A plausible biological rationale connecting PCSK9 silencing to potassium homeostasis
- Safety information (warnings and contraindications) from the EMA product information
- Clarification of the current EU regulatory status of Leqvio
- Any preclinical or clinical evidence for the predicted indication before further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization for the original indication is also listed as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Leqvio added as a quotation | Added a sourced section | [Leqvio — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/leqvio-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

