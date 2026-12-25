---
layout: default
title: Baricitinib
parent: AI Predictions (L5)
nav_order: 82
evidence_level: L5
indication_count: 2
monitor_inn: "Baricitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-12-25
description: "Baricitinib: predicted new indication colobomatous microphthalmia-rhizomelic dysplasia syndrome (evidence level L5). Approved use: Rheumatoid arthritis Baricitinib is indicated for the treatment of m…"
---

# Baricitinib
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

## Baricitinib: JAK inhibitor → colobomatous microphthalmia-rhizomelic dysplasia syndrome
{: .text-alpha }

## One-Sentence Summary

Baricitinib is an oral Janus kinase (JAK) inhibitor (EU brand name Olumiant).
The TxGNN model predicts it may be effective for **colobomatous microphthalmia-rhizomelic dysplasia syndrome**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

<!-- review:begin eu-lic-20261201s-baricitinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Baricitinib is an oral Janus kinase (JAK) inhibitor marketed in the European Union as Olumiant." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-baricitinib-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Rheumatoid arthritis Baricitinib is indicated for the treatment of moderate to severe active rheumatoid arthritis in adult patients who have responded inadequately to, or who are intolerant to one or more disease modifying anti rheumatic drugs (DMARDs). Olumiant may be used as monotherapy or in comb |
| Predicted New Indication | colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for baricitinib: "Baricitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function." ([DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf), label version 2026-10-09; accessed 2026-11-19.) Baricitinib is generally known as a JAK1/JAK2 inhibitor, which dampens signalling through the JAK-STAT pathway involved in immune and inflammatory responses.

Colobomatous microphthalmia-rhizomelic dysplasia syndrome is a rare developmental disorder affecting the eye and skeleton. No plausible link to JAK-STAT signalling was identified in the compiled data, and the very high model score (0.9994) is a computational output only. It should not be read as evidence of benefit. Such scores for rare congenital conditions may reflect artefacts of the underlying model data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004085 | Olumiant | baricitinib | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-baricitinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Olumiant (EMA product number EMEA/H/C/004085), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Rheumatoid arthritis
> Baricitinib is indicated for the treatment of moderate to severe active rheumatoid arthritis in adult patients who have responded inadequately to, or who are intolerant to one or more disease-modifying anti-rheumatic drugs (DMARDs). Baricitinib may be used as monotherapy or in combination with methotrexate (see sections 4.4, 4.5 and 5.1 for available data on different combinations).

Source: [Olumiant — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/olumiant-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004085; product information updated 13/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-baricitinib-1 -->

## Safety Considerations

- **Drug Interactions**: 100 potential interactions were recorded. The main ones are:
  - **Major**: hydrocortisone, triamcinolone, betamethasone, budesonide, dexamethasone, prednisolone, prednisone (corticosteroids), as well as deferiprone, ibritumomab tiuxetan, iobenguane (I-131) and tositumomab (I-131).
  - **Moderate**: morphine, acetylsalicylic acid, nitisinone, opium.
  - **Minor**: zinc salts (acetate, gluconate, sulfate).

Warnings and contraindications are not available in the compiled data. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no clinical trials or publications for this disease, and no mechanistic link to JAK inhibition was identified. The prediction is model-only (L5), so there is no basis to advance it.

**To proceed, the following is needed:**
- Mechanistic evidence connecting JAK-STAT signalling to the disease biology
- Preclinical or case-level data in the predicted disease
- Mechanism of action data and SmPC warnings and contraindications for safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf) |
| 2026-12-01 | “marketed in the EU” → EU brand name Olumiant | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Olumiant added as a quotation | Added a sourced section | [Olumiant — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/olumiant-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

