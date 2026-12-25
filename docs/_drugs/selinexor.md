---
layout: default
title: Selinexor
parent: AI Predictions (L5)
nav_order: 553
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Selinexor: predicted new indication Drug-induced osteoporosis (evidence level L5). Approved use: Multiple myeloma: in combination with bortezomib and dexamethasone af…"
monitor_inn: "Selinexor"
predicted_indications: ["drug-induced osteoporosis"]
---

# Selinexor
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

## Selinexor: From Multiple Myeloma to Drug-Induced Osteoporosis
{: .text-alpha }

## One-Sentence Summary

Selinexor is an oral drug used in combination regimens for relapsed or refractory multiple myeloma.
The TxGNN model predicts it may be effective for **drug-induced osteoporosis**,
but **no clinical trials and no publications** currently support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Multiple myeloma: in combination with bortezomib and dexamethasone after at least one prior therapy; or in combination with dexamethasone after at least four prior therapies in disease refractory to two proteasome inhibitors, two immunomodulatory agents and an anti-CD38 antibody |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9922 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for selinexor: "In nonclinical studies, selinexor reversibly inhibits nuclear export of tumor suppressor proteins (TSPs), growth regulators, and mRNAs of oncogenic proteins by blocking exportin 1 (XPO1). XPO1 inhibition by selinexor leads to accumulation of TSPs in the nucleus and reductions in several oncoproteins, such as c-myc and cyclin D1, cell cycle arrest, and apoptosis of cancer cells." ([DailyMed: Xpovio (selinexor) prescribing information, Karyopharm Therapeutics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6dd2682-75a6-4863-90a8-a3197f6f78a8), label version 2026-05-12; accessed 2026-11-19.) Selinexor is known from the literature to inhibit exportin 1 (XPO1, also called CRM1), a nuclear export protein. Its efficacy in multiple myeloma is the basis of its approval.

No established link between XPO1 inhibition and bone metabolism is supported by the data compiled for this report. Selinexor's known side effects (nausea, reduced appetite, weight loss, fatigue) could in theory worsen bone health rather than protect it. The prediction therefore rests on the model score alone, and a benefit is not plausible without further evidence.

Other predicted indications with more supporting material are mentioned in the next steps below.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005127 | Nexpovio | selinexor | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-selinexor-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Nexpovio (EMA product number EMEA/H/C/005127), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> NEXPOVIO is indicated:
> • in combination with bortezomib and dexamethasone for the treatment of adult patients with multiple myeloma who have received at least one prior therapy.
> • in combination with dexamethasone for the treatment of multiple myeloma in adult patients who have received at least four prior therapies and whose disease is refractory to at least two proteasome inhibitors, two immunomodulatory agents and an anti-CD38 monoclonal antibody, and who have demonstrated disease progression on the last therapy.

Source: [Nexpovio — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nexpovio-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005127; product information updated 05/08/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-selinexor-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (XPO1 / nuclear export inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions (nausea is a known common adverse effect) |
| Monitoring Items | Please refer to the SmPC warnings and precautions (haematological parameters such as CBC are generally advisable for antineoplastic agents) |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 81 interactions were identified. Examples of those rated Major: deferiprone, samarium (153Sm) lexidronam, adalimumab, baricitinib, certolizumab pegol, cladribine and clozapine. Moderate examples include strontium chloride Sr-89, roflumilast, chloramphenicol, zidovudine, azathioprine, alemtuzumab and several vaccines.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for drug-induced osteoporosis is model-only (Evidence Level L5), with no trials or literature, and no plausible bone-related mechanism.

<!-- review:begin eu-lic-20261031-selinexor-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction for drug-induced osteoporosis is model-only (Evidence Level L5), with no trials or literature, and no plausible bone-related mechanism. The only EU authorization is cancelled, and the safety label data are incomplete." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-selinexor-1 -->

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence linking XPO1 inhibition to bone metabolism
- Mechanism of action data (MOA)
- Warnings and contraindications from the SmPC
- An assessment of whether selinexor's known toxicities (weight loss, anorexia) could worsen bone health

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled, and the safety label data are incomplete" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xpovio (selinexor) prescribing information, Karyopharm Therapeutics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6dd2682-75a6-4863-90a8-a3197f6f78a8) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Nexpovio added as a quotation | Added a sourced section | [Nexpovio — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nexpovio-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

