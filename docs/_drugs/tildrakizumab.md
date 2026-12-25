---
layout: default
title: Tildrakizumab
parent: AI Predictions (L5)
nav_order: 614
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Tildrakizumab: predicted new indication Severe nonproliferative diabetic retinopathy (evidence level L5). Approved use: Moderate to severe plaque psoriasis in adults who are candidates for…"
monitor_inn: "Tildrakizumab"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract", "drug-induced osteoporosis"]
---

# Tildrakizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Tildrakizumab: From Plaque Psoriasis to Severe Nonproliferative Diabetic Retinopathy
{: .text-alpha }

## One-Sentence Summary

Tildrakizumab is an anti-IL-23 p19 monoclonal antibody, originally used to treat moderate to severe plaque psoriasis in adults who are candidates for systemic therapy.
The TxGNN model predicts it may be effective for **severe nonproliferative diabetic retinopathy**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Moderate to severe plaque psoriasis in adults who are candidates for systemic therapy |
| Predicted New Indication | Severe nonproliferative diabetic retinopathy |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tildrakizumab: "Tildrakizumab is a humanized IgG1/k monoclonal antibody that selectively binds to the p19 subunit of IL-23 and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in inflammatory and immune responses." ([DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde), label version 2026-11-02; accessed 2026-11-19.) Based on known information, tildrakizumab is an antibody that blocks the p19 subunit of IL-23. Its efficacy in plaque psoriasis, an IL-23/IL-17-driven inflammatory skin disease, has been established, and mechanistically it may be applicable to diabetic retinopathy.

The proposed link is that chronic low-grade inflammation, including IL-23/IL-17 signalling, may contribute to retinal microvascular damage in diabetic retinopathy. This is speculative. No data compiled for this report show that tildrakizumab acts on retinal disease.

The high TxGNN score (0.9963) is a model output only. Practical questions would also need answering, such as whether a systemic or intravitreal antibody could reach the retina safely and effectively. The other top predictions (such as diabetic cataract, 0.9921, with a near-identical score) come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Diabetic retinopathy itself (score 0.9953) is the most biologically plausible of the predicted indications.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004514 | Ilumetri | tildrakizumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-tildrakizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ilumetri (EMA product number EMEA/H/C/004514), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Ilumetri is indicated for the treatment of adults with moderate to severe plaque psoriasis who are candidates for systemic therapy.

Source: [Ilumetri — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ilumetri-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004514; product information updated 17/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-tildrakizumab-1 -->

## Safety Considerations

- **Drug Interactions**: 78 potential interactions were identified in total. The first 20 returned include:
  - **Major**: adalimumab, baricitinib, certolizumab pegol, cladribine. These are mostly other immunosuppressive or immunomodulatory agents, so combined immunosuppression is the main concern.
  - **Moderate**: roflumilast, tacrolimus, azathioprine, cyclosporine, alefacept, alemtuzumab, anakinra, canakinumab, denosumab, and several vaccines (tetanus toxoid, anthrax, live cholera vaccine).
  - **Minor**: zinc salts (sulfate, acetate, gluconate, chloride).

Other safety information (warnings and contraindications) is not available in the data compiled for this report. Please refer to the SmPC for it.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score. The evidence level is L5.

<!-- review:begin eu-lic-20261031-tildrakizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction is supported only by the TxGNN model score. There are no registered clinical trials or publications, the mechanism of action data are missing, and the only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-tildrakizumab-1 -->

**To proceed, the following is needed:**
- Mechanism of action data (e.g., from DrugBank) to support a mechanistic-link analysis
- Warnings and contraindications from the SmPC or package insert, which are needed for safety screening
- A literature and trial search for IL-23 pathway involvement in diabetic retinopathy, and preclinical (L4) evidence in retinal models
- An assessment of route and delivery feasibility (systemic vs. intravitreal) for retinal disease

<!-- review:begin eu-lic-20261106-tildrakizumab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "An assessment of route and delivery feasibility (systemic vs. intravitreal) for retinal disease / Clarification of why the EU authorization was cancelled (e.g., commercial or safety reasons)" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-tildrakizumab-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "There are no registered clinical trials or publications, the mechanism of action data are missing, and the only EU authorization is cancelle" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of why the EU authorization was cancelled (e.g., commercial or safety reasons)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ilumetri added as a quotation | Added a sourced section | [Ilumetri — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ilumetri-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

