---
layout: default
title: Sacituzumab Govitecan
parent: AI Predictions (L5)
nav_order: 543
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Sacituzumab Govitecan: predicted new indication Drug-induced osteoporosis (evidence level L5). Approved use: Monotherapy for adult patients with unresectable or metastatic triple…"
monitor_inn: "Sacituzumab govitecan"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract"]
---

# Sacituzumab Govitecan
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

## Sacituzumab govitecan: From Triple-Negative Breast Cancer to Drug-Induced Osteoporosis
{: .text-alpha }

## One-Sentence Summary

Sacituzumab govitecan (Trodelvy) was originally used to treat unresectable or metastatic triple-negative breast cancer.
The TxGNN model predicts it may be effective for **drug-induced osteoporosis**,
but **no clinical trials and no publications** currently support this prediction, which is a computational result only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Monotherapy for adult patients with unresectable or metastatic triple-negative breast cancer (mTNBC) who have received two or more prior systemic therapies, including at least one for advanced disease |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sacituzumab govitecan: "Sacituzumab govitecan-hziy is a Trop-2-directed antibody-drug conjugate. Sacituzumab is a humanized antibody that recognizes Trop-2. The small molecule, SN-38, is a topoisomerase I inhibitor, which is covalently attached to the antibody by a linker." ([DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d), label version 2026-06-24; accessed 2026-11-19.) Based on general knowledge, sacituzumab govitecan is a Trop-2-directed antibody-drug conjugate that delivers SN-38, a topoisomerase I inhibitor, to tumour cells. Its efficacy has been shown in metastatic triple-negative breast cancer.

No plausible mechanistic link to drug-induced osteoporosis can be established. Nothing in the data suggests a bone-protective effect, and cytotoxic chemotherapy is more often associated with bone loss than with bone protection. The high score (0.9978) reflects model output only and is not backed by trials or literature.

Other top predictions (severe nonproliferative diabetic retinopathy, diabetic retinopathy) share the same weakness. Their scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005182 | Trodelvy | sacituzumab govitecan | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-sacituzumab_govitecan-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Trodelvy (EMA product number EMEA/H/C/005182), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Triple-Negative Breast Cancer
> Trodelvy is indicated:
> • in combination with pembrolizumab, for the treatment of adult patients with unresectable locally advanced or metastatic triple-negative breast cancer (TNBC) who have not received prior systemic therapy for metastatic disease and whose tumours express PD-L1 with a combined positive score (CPS) ≥ 10 (see sections 4.2 and 5.1).
> • as monotherapy for the treatment of adult patients with unresectable locally advanced or metastatic triple-negative breast cancer (TNBC) who have not received prior systemic therapy for metastatic disease and who are not candidates for PD-1 or PD-L1 inhibitor therapy (see section 5.1).
> • as monotherapy for the treatment of adult patients with unresectable or metastatic TNBC who have received two or more prior systemic therapies, including at least one of them for advanced disease (see section 5.1)

Source: [Trodelvy — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/trodelvy-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005182; product information updated 15/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-sacituzumab_govitecan-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Antibody-drug conjugate with a cytotoxic topoisomerase I inhibitor payload (SN-38) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions (typically blood counts and liver and renal function) |
| Handling Protection | Handle according to cytotoxic drug handling regulations |

## Safety Considerations

- **Drug Interactions**: 40 interactions were recorded, including the following main ones.
  - **Major**: deferiprone, fostamatinib, adalimumab, apalutamide, certolizumab pegol, cladribine, dacomitinib, irinotecan, leflunomide, natalizumab, nilotinib, ozanimod
  - **Moderate**: alefacept, alemtuzumab, anakinra, canakinumab, dimethyl fumarate, lorlatinib, ocrelizumab, omacetaxine mepesuccinate

  Many of these are immunosuppressants or myelosuppressive agents, and irinotecan shares the SN-38 active metabolite pathway.

- **Other safety concerns**: Systemic cytotoxic exposure carries risks such as myelosuppression and diarrhoea. These are hard to justify in a non-oncologic, non-life-threatening condition.

For warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no trials, no literature, and no plausible mechanism. The cytotoxic profile of the drug makes the risk-benefit balance unfavourable for drug-induced osteoporosis.

<!-- review:begin eu-lic-20261106-sacituzumab_govitecan-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The cytotoxic profile of the drug makes the risk-benefit balance unfavourable for drug-induced osteoporosis. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-sacituzumab_govitecan-1 -->

**To proceed, the following is needed:**
- Mechanism of action data to assess any biological link to bone metabolism
- Preclinical or observational evidence supporting a bone-related effect
- Label warnings and contraindications from the SmPC to complete the safety review
- Clarification of the current regulatory status

<!-- review:begin eu-lic-20261106-sacituzumab_govitecan-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of why the EU authorization was cancelled and of the current regulatory status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-sacituzumab_govitecan-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "of why the EU authorization was cancelled and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Trodelvy added as a quotation | Added a sourced section | [Trodelvy — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/trodelvy-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

