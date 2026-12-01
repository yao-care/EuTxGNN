---
layout: default
title: Tezacaftor
parent: AI Predictions (L5)
nav_order: 606
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-20
description: "Tezacaftor: predicted new indication HIV infectious disease (evidence level L5). Approved use: Cystic fibrosis (CF) in patients aged 6 years and older with specific…"
monitor_inn: "Tezacaftor"
predicted_indications: ["HIV infectious disease", "leprosy", "multiple endocrine neoplasia"]
---

# Tezacaftor
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Tezacaftor: From Cystic Fibrosis to HIV Infectious Disease
{: .text-alpha }

## One-Sentence Summary

Tezacaftor is a CFTR corrector used in combination regimens to treat cystic fibrosis in patients with specific CFTR mutations. The TxGNN model predicts it may be effective for **HIV infectious disease**, but there are currently **0 clinical trials** and **0 publications** supporting this direction. The prediction is purely computational.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Cystic fibrosis (CF) in patients aged 6 years and older with specific CFTR mutations, in combination with ivacaftor |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9924 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for vanzacaftor, tezacaftor, and deutivacaftor (a combination product containing tezacaftor): "Vanzacaftor and tezacaftor bind to different sites on the CFTR protein and have an additive effect in facilitating the cellular processing and trafficking of select mutant forms of CFTR (including F508del- CFTR) to increase the amount of CFTR protein delivered to the cell surface compared to either molecule alone. The combined effect of vanzacaftor, tezacaftor and deutivacaftor is increased quantity and function of CFTR at the cell surface, resulting in increased CFTR activity as measured both by CFTR-mediated chloride transport in vitro and by sweat chloride in patients with CF." ([DailyMed: Alyftrek (vanzacaftor, tezacaftor, and deutivacaftor) prescribing information, Vertex Pharmaceuticals Incorporated](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e635909-c6fd-4f0d-ae77-cdff03653a20), label version 2026-08-26; accessed 2026-11-19.) Based on known information, tezacaftor is a CFTR corrector that improves the folding and trafficking of F508del-CFTR protein to the cell surface. It is used together with ivacaftor, or in triple combinations such as Kaftrio and Alyftrek, for cystic fibrosis.

The link between cystic fibrosis and HIV is weak. No mechanistic connection to antiviral activity has been identified. The high TxGNN score (0.9924) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological or clinical evidence. The other top-ranked prediction (leprosy) appears to reflect the same pattern and should be interpreted with caution.

In short, this prediction should be treated as a hypothesis-generating signal only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004682 | Symkevi | tezacaftor; ivacaftor | Valid |
| EMEA/H/C/005269 | Kaftrio | ivacaftor; tezacaftor; elexacaftor | Valid |
| EMEA/H/C/006382 | Alyftrek | deutivacaftor; tezacaftor; vanzacaftor calcium dihydrate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lic-20261201s-tezacaftor-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are valid, and the drug is marketed." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-tezacaftor-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

The only drug-interaction record in the compiled data is a pharmacological target entry (CFTR), which is the drug's intended target and not a clinical drug-drug interaction.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for HIV infectious disease rests only on a TxGNN model (deep learning) score. There are no clinical trials or publications, and no plausible mechanistic link between CFTR correction and antiviral activity. The current EU authorisation status is shown in the Quick Overview and in the table under EU Market Information.

<!-- review:begin eu-lic-20261201s-tezacaftor-2 -->

> **Review correction (2026-12-01)**: Originally stated: "The drug is marketed, with 3 valid licences out of 3." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-tezacaftor-2 -->

**To proceed, the following is needed:**
- Mechanism of action data for tezacaftor (for example from DrugBank)
- Warnings and contraindications from the SmPC, which are currently missing
- Preclinical evidence (for example in vitro antiviral assays) showing any anti-HIV activity

<!-- review:begin eu-lic-20261106-tezacaftor-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Preclinical evidence (for example in vitro antiviral assays) showing any anti-HIV activity / Verification of the reason for the cancelled EU authorization status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-tezacaftor-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Verification of the reason for the cancelled EU authorization status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Alyftrek (vanzacaftor, tezacaftor, and deutivacaftor) prescribing information, Vertex Pharmaceuticals Incorporated](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e635909-c6fd-4f0d-ae77-cdff03653a20) |
| 2026-12-01 | “All three licences are valid, marketed” → removed | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | “marketed, 3 valid licences out of 3” → pointer | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

