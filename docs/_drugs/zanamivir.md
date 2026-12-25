---
layout: default
title: Zanamivir
parent: AI Predictions (L5)
nav_order: 680
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Zanamivir: predicted new indication Pyelonephritis (evidence level L5). Approved use: Treatment of complicated and potentially life-threatening influenza A…"
monitor_inn: "Zanamivir"
predicted_indications: ["pyelonephritis", "disorder of tyrosine metabolism"]
---

# Zanamivir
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

## Zanamivir: From Influenza to Pyelonephritis
{: .text-alpha }

## One-Sentence Summary

Zanamivir is an antiviral neuraminidase inhibitor, originally used to treat complicated and potentially life-threatening influenza A or B infection.
The TxGNN model predicts it may be effective for **pyelonephritis**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
The prediction is purely computational and has no supporting mechanistic or clinical evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of complicated and potentially life-threatening influenza A or B virus infection in adult and paediatric patients (aged ≥6 months) when the virus is known or suspected to be resistant to other anti-influenza medicines, and/or other antivirals (including inhaled zanamivir) are not suitable |
| Predicted New Indication | Pyelonephritis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for zanamivir: "Zanamivir is an antiviral drug with activity against influenza virus. […] Zanamivir is an inhibitor of influenza virus neuraminidase (NA), an enzyme that releases viral particles from the plasma membrane of infected cells and promotes virus spread in the respiratory tract. In neuraminidase inhibition assays, zanamivir is active against all NA enzyme subtypes N1 to N9." ([DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d), label version 2026-07-23; accessed 2026-11-19.) Zanamivir is generally known as a viral neuraminidase inhibitor, and its efficacy is limited to influenza A and B viruses.

Pyelonephritis is a kidney infection caused predominantly by bacteria such as *E. coli*. Zanamivir has no known antibacterial activity, and no plausible pharmacological link between the original and predicted indications was identified. The high TxGNN score (0.9984) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; it is not backed by mechanistic or clinical evidence. In its current form, the prediction is not considered reasonable.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004102 | Dectova | zanamivir | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-zanamivir-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Dectova (EMA product number EMEA/H/C/004102), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Dectova is indicated for the treatment of complicated and potentially life-threatening influenza A or B virus infection in adult and paediatric patients (aged ≥ 6 months) when:
> • The patient’s influenza virus is known or suspected to be resistant to anti-influenza medicinal products other than zanamivir, and/or
> • Other anti-viral medicinal products for treatment of influenza, including inhaled zanamivir, are not suitable for the individual patient.

Source: [Dectova — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dectova-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004102; product information updated 10/11/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-zanamivir-1 -->

## Safety Considerations

- **Drug Interactions**: 8 potential interactions were identified. One is rated Moderate: insulin human (inhalation, rapid acting). Seven others have an unclassified severity: clarithromycin, loratadine, montelukast, ketotifen, fexofenadine, ibuprofen and diclofenac.
- **Knowledge-graph contraindication signals** (from drug-disease network data, not label text): epilepsy, chronic obstructive pulmonary disease, severe early-onset COPD, bronchial disease, and delirium.

Please refer to the SmPC for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on the TxGNN model (deep learning) score, which may reflect similarities the model learned between related diseases, not biological evidence. Zanamivir acts on viral neuraminidase and has no known antibacterial activity, and no clinical trials or relevant publications support its use in pyelonephritis.

<!-- review:begin eu-lic-20261106-zanamivir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Zanamivir acts on viral neuraminidase and has no known antibacterial activity, and no clinical trials or relevant publications support its use in pyelonephritis. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-zanamivir-1 -->

**To proceed, the following is needed:**
- Any preclinical evidence of activity against uropathogenic bacteria or a relevant mechanism
- Mechanism of action data for zanamivir
- Warnings and contraindications from the SmPC to enable safety screening
- Review of the predicted indications ranked 2-10, which also have no supporting evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Dectova added as a quotation | Added a sourced section | [Dectova — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dectova-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

