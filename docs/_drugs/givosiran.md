---
layout: default
title: Givosiran
parent: AI Predictions (L5)
nav_order: 284
evidence_level: L5
indication_count: 9
monitor_inn: "Givosiran"
predicted_indications: ["primitive portal vein thrombosis", "hepatoportal sclerosis", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "hepatopulmonary syndrome", "chronic hepatitis C virus infection", "glycogen storage disease due to hepatic glycogen synthase deficiency", "chronic hepatitis B virus infection", "disorder of phenylalanine metabolism"]
last_modified_at: 2026-12-25
description: "Givosiran: predicted new indication Primitive portal vein thrombosis (evidence level L5). Approved use: Treatment of acute hepatic porphyria (AHP) in adults and adolescents…"
---

# Givosiran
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

## Givosiran: From Acute Hepatic Porphyria to Primitive Portal Vein Thrombosis
{: .text-alpha }

## One-Sentence Summary

Givosiran is used to treat acute hepatic porphyria (AHP) in adults and adolescents aged 12 years and older.
The TxGNN model predicts it may be effective for **primitive portal vein thrombosis**,
but **no clinical trials and no publications** were found in the data compiled for this report, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of acute hepatic porphyria (AHP) in adults and adolescents aged 12 years and older |
| Predicted New Indication | Primitive portal vein thrombosis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for givosiran: "Givosiran is a double-stranded small interfering RNA that causes degradation of aminolevulinate synthase 1 ( ALAS1 ) mRNA in hepatocytes through RNA interference, reducing the elevated levels of liver ALAS1 mRNA. This leads to reduced circulating levels of neurotoxic intermediates aminolevulinic acid (ALA) and porphobilinogen (PBG), factors associated with attacks and other disease manifestations of AHP." ([DailyMed: Givlaari (givosiran sodium) prescribing information, Alnylam Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=167e663c-11e1-497b-a3fc-951d65d58eaa), label version 2025-09-10; accessed 2026-11-19.) From general drug knowledge, givosiran is a small interfering RNA (siRNA) that targets ALAS1 (aminolevulinate synthase 1) in liver cells. Silencing ALAS1 lowers the build-up of the heme-pathway intermediates ALA and PBG, which drive attacks in acute hepatic porphyria.

No clear mechanistic link to portal vein thrombosis was identified. That condition is a vascular and coagulation disorder, and nothing established connects it to ALAS1 suppression. The score of 1.0000 comes from the TxGNN model (deep learning). The same score appears for several other unrelated liver conditions, which suggests it does not discriminate well between them. The score may reflect similarities the model learned between related diseases, not biological evidence.

Other predicted indications (hepatoportal sclerosis, idiopathic copper-associated cirrhosis, early-onset familial noncirrhotic portal hypertension, hepatopulmonary syndrome, chronic hepatitis C and B, a hepatic glycogen storage disease, and a disorder of phenylalanine metabolism) likewise have no trials or literature and no established mechanistic link.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004775 | Givlaari | Givosiran | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-givosiran-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Givlaari (EMA product number EMEA/H/C/004775), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Givlaari is indicated for the treatment of acute hepatic porphyria (AHP) in adults and adolescents aged 12 years and older.

Source: [Givlaari — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/givlaari-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004775; product information updated 24/09/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-givosiran-1 -->

## Safety Considerations

- **Drug Interactions**: 87 interactions were recorded, and the first 20 are listed in the compiled data. One is rated Major: **eliglustat**. The others listed are rated Moderate, including amphotericin B (several formulations), aminoglycosides (kanamycin, neomycin, streptomycin), vancomycin, mesalazine and related aminosalicylates (balsalazide, olsalazine, sulfasalazine), metoclopramide, naltrexone, exenatide, fenfluramine, dexfenfluramine, alosetron and caffeine.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications and no plausible mechanistic link to portal vein thrombosis. The score is shared by several unrelated indications, so it is not enough to justify progressing. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data, so the mechanistic analysis can be completed
- Warnings and contraindications from the EMA product information, which are needed before safety screening
- Any preclinical or clinical evidence that ALAS1 or heme-pathway modulation affects portal vein thrombosis
- A review of the full drug interaction list, especially for the Major interaction with eliglustat

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Givlaari (givosiran sodium) prescribing information, Alnylam Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=167e663c-11e1-497b-a3fc-951d65d58eaa) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Givlaari added as a quotation | Added a sourced section | [Givlaari — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/givlaari-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

