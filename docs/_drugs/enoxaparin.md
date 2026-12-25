---
layout: default
title: Enoxaparin
parent: AI Predictions (L5)
nav_order: 227
evidence_level: L5
indication_count: 1
monitor_inn: "Enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
last_modified_at: 2026-12-25
description: "Enoxaparin: predicted new indication thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). Approved use: Inhixa is indicated for adults for: Prophylaxis of venous thromb…"
---

# Enoxaparin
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

## Enoxaparin: Low-molecular-weight heparin (antithrombin-dependent factor Xa inhibitor) → Thrombophilia due to protein C deficiency, autosomal recessive
{: .text-alpha }

## One-Sentence Summary

Enoxaparin is a low-molecular-weight heparin anticoagulant used to prevent and treat blood clots.
The TxGNN model predicts it may be effective for **thrombophilia due to protein C deficiency, autosomal recessive**,
but **no clinical trials and no publications** are currently available to support this prediction, so it rests on the model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Inhixa is indicated for adults for:  Prophylaxis of venous thromboembolism, particularly in patients undergoing orthopaedic, general or oncological surgery. Prophylaxis of venous thromboembolism in patients bedridden due to acute illnesses including acute heart failure, acute respiratory failure, se |
| Predicted New Indication | thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 2) |
| Number of Authorizations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for enoxaparin: "Enoxaparin is a low molecular weight heparin which has antithrombotic properties." ([DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59), label version 2026-05-28; accessed 2026-11-19.) Based on general pharmacology, enoxaparin is a low-molecular-weight heparin that potentiates antithrombin III and inhibits factor Xa, which reduces thrombin generation and clot formation.

Protein C deficiency weakens one of the body's natural anticoagulant pathways and leaves patients prone to thrombosis. An anticoagulant acting through a separate pathway (antithrombin and factor Xa) is therefore biologically plausible here, and heparins are used in clinical practice as anticoagulant cover in this condition.

However, the compiled data contain no trials and no literature for this specific disease. The high score (0.9958) is a computational prediction only and does not demonstrate efficacy or safety in this population.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004264 | Inhixa | enoxaparin sodium | Valid |
| EMEA/H/C/003795 | Thorinane | enoxaparin sodium | Lapsed |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-enoxaparin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Inhixa (EMA product number EMEA/H/C/004264), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Inhixa is indicated in adults for:
> Prophylaxis of venous thromboembolic disease in moderate and high risk surgical patients, in particular those undergoing orthopaedic or general surgery including cancer surgery.

Source: [Inhixa — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/inhixa-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004264; product information updated 16/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-enoxaparin-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 records; the main ones listed here are all rated Major.
  - Acetylsalicylic acid
  - Abciximab
  - Alteplase
  - Ketorolac
  - Ibuprofen
  - Acalabrutinib
  - Deferasirox
  - Trastuzumab emtansine
  - Ibritumomab tiuxetan
  - Tositumomab / Tositumomab (I-131)

  Most of these are expected to raise bleeding risk through additive effects on haemostasis. Several Moderate interactions are also recorded (e.g. fenfluramine, sibutramine, sugammadex, aliskiren).

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible, but no trials or publications address this disease, so the evidence level is L5 and rests on the model score only.

**To proceed, the following is needed:**
- Literature review and trial search focused on heparin or low-molecular-weight heparin use in protein C deficiency
- Detailed mechanism of action data
- Warnings and contraindications from the SmPC for safety screening, including bleeding risk in this population
- Confirmation of suitable routes and dosing for this rare condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Inhixa added as a quotation | Added a sourced section | [Inhixa — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/inhixa-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

