---
layout: default
title: Icatibant
parent: AI Predictions (L5)
nav_order: 306
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Icatibant"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "pseudo-von Willebrand disease", "primary release disorder of platelets", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "Glanzmann thrombasthenia"]
description: "Icatibant: predicted new indication Serpinopathy with toxic serpin polymerization (evidence level L5). Approved use: Firazyr is indicated for symptomatic treatment of acute attacks of he…"
---

# Icatibant
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Icatibant: Serpinopathy with toxic serpin polymerization
{: .text-alpha }

## One-Sentence Summary

Icatibant is a synthetic peptide that blocks bradykinin receptors and has been authorised in the EU (current status: see the Quick Overview and the table under EU Market Information).
The TxGNN model predicts it may be effective for **serpinopathy with toxic serpin polymerization**.
There are currently **no clinical trials** and **no publications** supporting this direction, so the prediction rests on the model alone.

<!-- review:begin eu-lic-20261201e-icatibant-1 -->

> **Review correction (2026-12-01)**: Originally stated: "and is currently marketed in the EU." The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-icatibant-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Firazyr is indicated for symptomatic treatment of acute attacks of hereditary angioedema (HAE) in adults (with C1-esterase-inhibitor deficiency).; Icatibant Accord is indicated for symptomatic treatment of acute attacks of hereditary angioedema (HAE) in adults, adolescents and children aged 2 years  |
| Predicted New Indication | Serpinopathy with toxic serpin polymerization |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Icatibant is a peptide that blocks the bradykinin B2 receptor and also binds the B1 receptor. According to the Mechanism of Action section of the US FDA-approved prescribing information for icatibant: "Icatibant is a competitive antagonist selective for the bradykinin B2 receptor, with an affinity similar to bradykinin. Hereditary angioedema is caused by an absence or dysfunction of C1-esterase-inhibitor, a key regulator of the Factor XII/kallikrein proteolytic cascade that leads to bradykinin production." ([DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540), label version 2025-07-07; accessed 2026-11-19.) The pharmacology data show that it acts on bradykinin signalling.

The model's score is very high (0.9999), probably because the disease sits close to serpin-family protein biology in the model's learned associations. The score is a ranking from the model, not evidence of benefit.

The mechanistic link is weak. Icatibant works downstream on the B2 receptor. It does not prevent or reverse the abnormal polymerization of serpin proteins, which is the core problem in this disease group. No bradykinin-dependent step has been shown to drive the disease, so any benefit would be speculative.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000899 | Firazyr | icatibant | Valid |
| EMEA/H/C/005083 | Icatibant Accord | icatibant acetate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-icatibant-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Firazyr (EMA product number EMEA/H/C/000899), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Firazyr is indicated for symptomatic treatment of acute attacks of hereditary angioedema (HAE) in adults, adolescents and children aged 2 years and older, with C1-esterase-inhibitor deficiency.

Source: [Firazyr — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/firazyr-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000899; product information updated 06/08/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-icatibant-1 -->

## Safety Considerations

- **Drug Interactions**: 12 interaction records were found. Ten are moderate-level interactions with ACE inhibitors: benazepril, captopril, enalapril, perindopril, trandolapril, moexipril, lisinopril, quinapril, ramipril and fosinopril. The other two records describe icatibant's binding to the bradykinin B1 and B2 receptors rather than drug-drug interactions.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no trials or publications behind it (evidence level L5). Icatibant's bradykinin B2 receptor blockade has no established link to the disease mechanism of serpin polymerization.

**To proceed, the following is needed:**
- A plausible biological rationale showing a bradykinin-dependent component in this disease
- Preclinical or mechanistic studies in relevant disease models
- Detailed mechanism-of-action documentation for icatibant
- Review of SmPC warnings and contraindications before any clinical consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "A detailed mechanism-of-action record is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540) |
| 2026-12-01 | "and is currently marketed in the EU." → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-22 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540) |
| 2026-12-22 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Firazyr added as a quotation | Added a sourced section | [Firazyr — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/firazyr-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

