---
layout: default
title: Reslizumab
parent: AI Predictions (L5)
nav_order: 519
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "Reslizumab"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets"]
description: "Reslizumab: predicted new indication Thrombocytopenia due to immune destruction (evidence level L5). Approved use: Cinqaero is indicated as add-on therapy in adult patients with severe…"
---

# Reslizumab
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

## Reslizumab: Thrombocytopenia due to immune destruction
{: .text-alpha }

## One-Sentence Summary

Reslizumab is an anti-IL-5 monoclonal antibody, originally authorized in the EU as add-on therapy for severe eosinophilic asthma.
The TxGNN model predicts it may be effective for **thrombocytopenia due to immune destruction**,
but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction, so it is a model-only signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Cinqaero is indicated as add-on therapy in adult patients with severe eosinophilic asthma inadequately controlled despite high dose inhaled corticosteroids plus another medicinal product for maintenance treatment. |
| Predicted New Indication | Thrombocytopenia due to immune destruction |
| TxGNN Prediction Score | 0.9953 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for reslizumab: "Reslizumab is an interleukin-5 antagonist (IgG4, kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Reslizumab binds to IL-5 with a dissociation constant of 81 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil surface." ([DailyMed: Cinqair (reslizumab) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=053b9158-2a5b-48b9-bf47-5fa78a35ec33), label version 2020-02-29; accessed 2026-11-19.) Reslizumab is known to be an anti-IL-5 monoclonal antibody. By blocking IL-5 signaling it reduces eosinophil numbers and activity, which is why it works in severe eosinophilic asthma.

The link to immune-mediated thrombocytopenia is weak. This condition is mainly driven by autoantibody-mediated platelet destruction and impaired platelet production, and eosinophil or IL-5 pathways are not an established driver. No trials or publications back the prediction.

The same applies to the other platelet-related predictions, such as primary release disorder of platelets, pseudo-von Willebrand disease, autoimmune thrombocytopenia, Glanzmann thrombasthenia, neonatal thrombocytopenia, and Evans syndrome. All of them are model-only signals with no supporting mechanism.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for immune thrombocytopenia.

---

## Literature Evidence

Currently no related literature available for immune thrombocytopenia.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003912 | Cinqaero | reslizumab | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-reslizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Cinqaero (EMA product number EMEA/H/C/003912), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> CINQAERO is indicated as add-on therapy in adult patients with severe eosinophilic asthma inadequately controlled despite high-dose inhaled corticosteroids plus another medicinal product for maintenance treatment (see section 5.1).

Source: [Cinqaero — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cinqaero-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003912; product information updated 11/04/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-reslizumab-1 -->

## Safety Considerations

Please refer to the SmPC for safety information. No drug interaction records were found in the data compiled for this report.

<!-- review:begin eu-lic-20261106-reslizumab-3 -->

> **Review correction (2026-11-24)**: Originally stated: "No drug interaction records were found in the data compiled for this report. Because the product's EU authorization has been cancelled, any use would need to rely on the previously approved labeling and on new safety assessment." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-reslizumab-3 -->

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication rests only on a TxGNN model (deep learning) score (L5). It has no clinical trials or publications, and its mechanistic rationale is weak.

<!-- review:begin eu-lic-20261031-reslizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "It has no clinical trials or publications, and its mechanistic rationale is weak. In addition, the only EU authorization has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-reslizumab-1 -->

**To proceed, the following is needed:**
- Detailed mechanism of action data to assess whether any IL-5/eosinophil role exists in immune thrombocytopenia
- Preclinical or observational evidence linking IL-5 blockade to platelet destruction
- Safety information from the SmPC
- A completed Phase 2 randomized, placebo-controlled pilot ([NCT01111305](https://clinicaltrials.gov/study/NCT01111305), n=31) tested single-dose reslizumab for reducing eosinophilia after diethylcarbamazine treatment of Loa loa infection. It was published as an RCT ([PMID 32910141](https://pubmed.ncbi.nlm.nih.gov/32910141/), 2021). A related review is also available ([PMID 33326992](https://pubmed.ncbi.nlm.nih.gov/33326992/), 2021). The study is small and a pilot, so efficacy as a therapeutic indication is not established.

<!-- review:begin eu-lic-20261106-reslizumab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Safety information from the SmPC, plus clarification of the reasons for and implications of the authorization cancellation" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-reslizumab-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "plus clarification of the reasons for and implications of the authorization cancellation" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Because the product's EU authorization has been cancelled, any use would need to rely on the previously approved labeling and on new safety " | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cinqair (reslizumab) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=053b9158-2a5b-48b9-bf47-5fa78a35ec33) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Cinqaero added as a quotation | Added a sourced section | [Cinqaero — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cinqaero-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

