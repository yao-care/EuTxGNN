---
layout: default
title: Levetiracetam
parent: AI Predictions (L5)
nav_order: 364
evidence_level: L5
indication_count: 1
monitor_inn: "Levetiracetam"
predicted_indications: ["beta-ketothiolase deficiency"]
last_modified_at: 2026-12-25
description: "Levetiracetam: predicted new indication beta-ketothiolase deficiency (evidence level L5). Approved use: Keppra is indicated as monotherapy in the treatment of partial-onset…"
---

# Levetiracetam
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

## Levetiracetam: SV2A modulator (antiepileptic) → beta-ketothiolase deficiency
{: .text-alpha }

## One-Sentence Summary

Levetiracetam is an antiepileptic drug that works by modulating synaptic vesicle protein SV2A.
The TxGNN model predicts it may be relevant to **beta-ketothiolase deficiency**,
but **no clinical trials and no publications** currently support this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Keppra is indicated as monotherapy in the treatment of partial-onset seizures with or without secondary generalisation in patients from 16 years of age with newly diagnosed epilepsy. Keppra is indicated as adjunctive therapy:  in the treatment of partial-onset seizures with or without secondary gene |
| Predicted New Indication | beta-ketothiolase deficiency |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 9 of 9) |
| Number of Authorizations | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for levetiracetam: "The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis." ([DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e), label version 2026-11-11; accessed 2026-11-19.) Levetiracetam is generally known as an antiepileptic that acts on the synaptic vesicle protein SV2A.

Beta-ketothiolase deficiency is an inherited disorder of ketone body and isoleucine metabolism. Its main neurological risk is ketoacidotic crisis, not primary epilepsy. No mechanistic link between SV2A modulation and this metabolic defect is evident.

The prediction is not backed by any trial or publication and is most likely an artifact of proximity in the model's network of relationships. It should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000277 | Keppra | levetiracetam | Valid |
| EMEA/H/C/002024 | Matever | levetiracetam | Valid |
| EMEA/H/C/002051 | Levetiracetam Sun | levetiracetam | Valid |
| EMEA/H/C/002244 | Levetiracetam ratiopharm | levetiracetam | Valid |
| EMEA/H/C/002290 | Levetiracetam Accord | levetiracetam | Valid |
| EMEA/H/C/002305 | Levetiracetam Actavis Group | levetiracetam | Valid |
| EMEA/H/C/002316 | Levetiracetam Teva | levetiracetam | Valid |
| EMEA/H/C/002355 | Levetiracetam Actavis | levetiracetam | Valid |
| EMEA/H/C/002783 | Levetiracetam Hospira | levetiracetam | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-levetiracetam-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Keppra (EMA product number EMEA/H/C/000277), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Keppra is indicated as monotherapy in the treatment of partial onset seizures with or without secondary generalisation in adults and adolescents from 16 years of age with newly diagnosed epilepsy.
> Keppra is indicated as adjunctive therapy

Source: [Keppra — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/keppra-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000277; product information updated 01/04/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-levetiracetam-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screen. The ones listed at moderate level include morphine (including liposomal), dronabinol, metoclopramide, nabilone, opium and sibutramine. Several others (e.g. metformin, omeprazole, pantoprazole, vancomycin) are of unknown significance.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9990) but no supporting trials or literature, and no plausible mechanistic link to the drug's action. Evidence level is L5.

**To proceed, the following is needed:**
- Any mechanistic or preclinical rationale linking SV2A modulation to ketone/isoleucine metabolism
- Detailed mechanism of action data
- Warnings and contraindications from the SmPC
- A review of whether the disease's low prevalence and metabolic (not epileptic) nature justify any study

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Keppra added as a quotation | Added a sourced section | [Keppra — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/keppra-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

