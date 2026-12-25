---
layout: default
title: Tenecteplase
parent: AI Predictions (L5)
nav_order: 599
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "Tenecteplase"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyropoikilocytosis, hereditary", "pyruvate kinase deficiency of red cells"]
description: "Tenecteplase: predicted new indication Congenital coronary artery anomaly (evidence level L5). Approved use: Metalyse is indicated for the thrombolytic treatment of suspected myo…"
---

# Tenecteplase
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Tenecteplase: Congenital coronary artery anomaly
{: .text-alpha }

## One-Sentence Summary

Tenecteplase is a clot-dissolving (thrombolytic) drug, originally used to treat ST-elevation myocardial infarction and acute ischaemic stroke.
but **no clinical trials** and **no publications** specific to this subtype are currently available. This is effectively a subtype of the already approved indication rather than a true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metalyse is indicated for the thrombolytic treatment of suspected myocardial infarction with persistent ST elevation or recent left-bundle-branch block within six hours after the onset of acute-myocardial-infarction symptoms. Metalyse is indicated in adults for the thrombolytic treatment of acute is |
| Predicted New Indication | Congenital coronary artery anomaly |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 (no direct studies; indirect support from the approved parent indication) |
| EU Market Status | Marketed (valid licences: 1 of 2) |
| Number of Authorizations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tenecteplase: "Tenecteplase is a modified form of human tissue plasminogen activator (tPA) that binds to fibrin and converts plasminogen to plasmin. In the presence of fibrin, in vitro studies demonstrate that tenecteplase-mediated conversion of plasminogen to plasmin is increased relative to its conversion in the absence of fibrin." ([DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84), label version 2025-12-15; accessed 2026-11-19.) Based on known information, tenecteplase is a fibrin-specific tissue plasminogen activator. It dissolves the clot that blocks a coronary artery, and this has been established in ST-elevation myocardial infarction (STEMI).

Posterolateral myocardial infarction is an anatomical subtype of the same disease. The cause is the same (a thrombotic blockage of a coronary artery), so the mechanism applies directly. The very high TxGNN score likely reflects this overlap with the approved indication.

Because no trials or literature specific to this subtype were provided, the support is indirect. Other predictions among the top 10 (for example chromosomal deletion and red-cell enzyme disorders) have no identifiable mechanistic link and appear to be model artefacts.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for posterolateral myocardial infarction.

For context, other predicted indications have some indirect literature. For coronary stenosis, a small randomized feasibility study of low-dose intracoronary tenecteplase during primary PCI ([31870492](https://pubmed.ncbi.nlm.nih.gov/31870492/), 2020, 40 patients) and a comparison of tenecteplase-facilitated angioplasty versus thrombolysis alone ([16053952](https://pubmed.ncbi.nlm.nih.gov/16053952/), 2005) were retrieved. For septal myocardial infarction, only case reports and an unrelated pulmonary embolism study were found.

<!-- review:begin eu-lic-20261106-tenecteplase-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The authorization status is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-tenecteplase-1 -->

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000306 | Metalyse | tenecteplase | Valid |
| EMEA/H/C/000307 | Tenecteplase Boehringer Ingelheim Pharma GmbH Co. KG | tenecteplase | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-tenecteplase-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Metalyse (EMA product number EMEA/H/C/000306), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Metalyse is indicated in adults for the thrombolytic treatment of suspected myocardial infarction with persistent ST elevation or recent left Bundle Branch Block within 6 hours after the onset of acute myocardial infarction (AMI) symptoms.

Source: [Metalyse — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/metalyse-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000306; product information updated 21/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-tenecteplase-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were recorded; the first 20 retrieved are summarized here.
  - Major: abciximab, apixaban, betrixaban, acalabrutinib, avapritinib, deferasirox, ibritumomab tiuxetan, tositumomab (including I-131). Most of these relate to increased bleeding risk.
  - Moderate: acetylsalicylic acid, ibuprofen, ketorolac, celecoxib, topical diclofenac, aminocaproic acid, omega-3 fatty acids, fenfluramine, dexfenfluramine, sibutramine.

Please refer to the SmPC for warnings and contraindications, as these were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There is no direct trial or literature evidence. Safety label data, a blocking gap, is also missing.

<!-- review:begin eu-lic-20261106-tenecteplase-2 -->

> **Review correction (2026-11-24)**: Originally stated: "There is no direct trial or literature evidence, and the EU authorization is recorded as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-tenecteplase-2 -->

**To proceed, the following is needed:**
- Confirm the current EU authorization status of Metalyse
- Obtain the EMA product information (warnings and contraindications) to allow safety screening
- Obtain mechanism of action data (for example from DrugBank)
- Clarify whether this subtype needs separate evaluation or is already covered by the STEMI indication
- Subtype-specific clinical data, if a separate claim is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The authorization status is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "and the EU authorization is recorded as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Metalyse added as a quotation | Added a sourced section | [Metalyse — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/metalyse-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

