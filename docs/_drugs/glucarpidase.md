---
layout: default
title: Glucarpidase
parent: AI Predictions (L5)
nav_order: 289
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Glucarpidase: predicted new indication Diabetic cataract (evidence level L5). Approved use: Reduction of toxic plasma methotrexate concentration in adults and ch…"
monitor_inn: "Glucarpidase"
predicted_indications: ["diabetic cataract", "diabetic retinopathy", "immature cataract", "craniostenosis cataract", "tetanic cataract", "mature cataract", "diabetes mellitus type 2 associated cataract", "nuclear senile cataract", "cortical cataract", "senile cataract"]
---

# Glucarpidase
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

## Glucarpidase: From Methotrexate Toxicity to Diabetic Cataract
{: .text-alpha }

## One-Sentence Summary

Glucarpidase is an enzyme originally used to lower toxic plasma methotrexate levels in patients whose methotrexate clearance is delayed.
The TxGNN model predicts it may be effective for **diabetic cataract**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
The prediction rests on the computational model alone and has no mechanistic or clinical backing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Reduction of toxic plasma methotrexate concentration in adults and children (aged 28 days and older) with delayed methotrexate elimination or at risk of methotrexate toxicity |
| Predicted New Indication | Diabetic cataract |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for glucarpidase: "Glucarpidase is a recombinant bacterial enzyme that hydrolyzes the carboxyl- terminal glutamate residue from folic acid and classical antifolates such as methotrexate. Glucarpidase converts methotrexate to its inactive metabolites 4-deoxy-4-amino-N 10 - methylpteroic acid (DAMPA) and glutamate." ([DailyMed: Voraxaze (glucarpidase) prescribing information, BTG International Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acaef5a6-b740-40e3-8ffe-74a75c74745c), label version 2024-11-27; accessed 2026-11-19.) Based on known information, glucarpidase is a recombinant bacterial carboxypeptidase G2. It hydrolyzes methotrexate and other folates into inactive metabolites in plasma, which is how it rescues patients from methotrexate toxicity.

This mechanism has no known connection to diabetic cataract. Glucarpidase has no recognized role in the polyol pathway, aldose reductase activity, or lens opacification under high blood glucose. The high TxGNN score is a TxGNN model (deep learning) prediction and is not supported by biological or clinical data.

The other top predictions are also cataract subtypes (tetanic, mature, immature, nuclear senile, cortical, senile and others) plus diabetic retinopathy. Several share identical scores (0.9983). These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, rather than a disease-specific signal. Practical feasibility is also doubtful. Glucarpidase is a systemically administered protein with immunogenicity concerns, which makes chronic or ocular use unlikely.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005467 | Voraxaze | glucarpidase | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-glucarpidase-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Voraxaze (EMA product number EMEA/H/C/005467), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Voraxaze is indicated to reduce toxic plasma methotrexate concentration in adults and children (aged 28 days and older) with delayed methotrexate elimination or at risk of methotrexate toxicity.

Source: [Voraxaze — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/voraxaze-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005467; product information updated 07/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-glucarpidase-1 -->

## Safety Considerations

- **Drug Interactions**: 8 interactions were found, all rated Moderate (source: DDInter):
  - Folate-pathway drugs and antagonists: leucovorin, levoleucovorin, pemetrexed, pralatrexate, trimetrexate, trimethoprim, pyrimethamine, proguanil

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials, no publications, and no plausible mechanism. Glucarpidase acts on methotrexate in plasma and has no known link to lens or retinal disease.

<!-- review:begin eu-lic-20261031-glucarpidase-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Glucarpidase acts on methotrexate in plasma and has no known link to lens or retinal disease. Its only EU authorization is cancelled, and it is a systemic enzyme poorly suited to chronic ocular use." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-glucarpidase-1 -->

**To proceed, the following is needed:**
- A credible biological rationale linking glucarpidase activity to lens or retinal pathology
- Preclinical data in a relevant diabetic cataract model
- Mechanism of action data from DrugBank
- Safety information from the SmPC (warnings and contraindications)
- Assessment of route and formulation feasibility (systemic enzyme vs. ocular delivery) and immunogenicity

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Its only EU authorization is cancelled, and it is a systemic enzyme poorly suited to chronic ocular use" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Voraxaze (glucarpidase) prescribing information, BTG International Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acaef5a6-b740-40e3-8ffe-74a75c74745c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Voraxaze added as a quotation | Added a sourced section | [Voraxaze — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/voraxaze-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

