---
layout: default
title: Tivozanib
parent: AI Predictions (L5)
nav_order: 622
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Tivozanib: predicted new indication Endocervical carcinoma (evidence level L5). Approved use: First-line treatment of adult patients with advanced renal cell carci…"
monitor_inn: "Tivozanib"
predicted_indications: ["endocervical carcinoma", "uterine ligament adenocarcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "cervical adenosquamous carcinoma, glassy cell variant", "uterine ligament endometrioid adenocarcinoma", "uterine ligament mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma", "cervical mucinous adenocarcinoma, minimal deviation variant"]
---

# Tivozanib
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

## Tivozanib: From Renal Cell Carcinoma to Endocervical Carcinoma
{: .text-alpha }

## One-Sentence Summary

Tivozanib is a VEGF receptor tyrosine kinase inhibitor originally used to treat advanced renal cell carcinoma (RCC).
The TxGNN model predicts it may be effective for **endocervical carcinoma**,
but currently **no clinical trials and no publications** support this direction. The prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | First-line treatment of adult patients with advanced renal cell carcinoma (RCC), and adult patients who are VEGFR and mTOR pathway inhibitor-naïve following disease progression after one prior cytokine therapy for advanced RCC |
| Predicted New Indication | Endocervical carcinoma |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Tivozanib inhibits all three VEGF receptor tyrosine kinases (VEGFR-1/FLT1, VEGFR-2/KDR and VEGFR-3/FLT4) with equal potency. This blocks VEGF-driven angiogenesis, which is the basis of its use in advanced renal cell carcinoma. The description here comes from target pharmacology data. According to the Mechanism of Action section of the US FDA-approved prescribing information for tivozanib: "Tivozanib is a tyrosine kinase inhibitor. In vitro cellular kinase assays demonstrated that tivozanib inhibits phosphorylation of vascular endothelial growth factor receptor (VEGFR)-1, VEGFR-2 and VEGFR-3 and inhibits other kinases including c-kit and PDGFR β at clinically relevant concentrations." ([DailyMed: Fotivda (tivozanib) prescribing information, AVEO Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de77155c-ecf2-4f15-9758-21d271449d83), label version 2026-11-11; accessed 2026-11-19.)

Cervical cancers, including endocervical adenocarcinoma, depend in part on VEGF-driven angiogenesis. Anti-angiogenic therapy with bevacizumab has shown benefit in advanced cervical cancer. This gives a plausible but indirect rationale for VEGFR inhibition in this setting.

The very high TxGNN score (0.998) is a computational prediction only. Other highly ranked predictions are closely related rare gynaecological adenocarcinoma subtypes (for example uterine ligament, cervical mucinous and glassy cell variants). This suggests the score may partly reflect ontology proximity between related cervical and uterine cancer terms rather than disease-specific biology.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004131 | Fotivda | tivozanib | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-tivozanib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Fotivda (EMA product number EMEA/H/C/004131), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Fotivda is indicated for the first line treatment of adult patients with advanced renal cell carcinoma (RCC) and for adult patients who are VEGFR and mTOR pathway inhibitor-naïve following disease progression after one prior treatment with cytokine therapy for advanced RCC.

Source: [Fotivda — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/fotivda-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004131; product information updated 17/07/2023; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-tivozanib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (VEGFR tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 7 records were retrieved. Four are drug-drug interactions and three are target-pharmacology entries (FLT1, KDR, FLT4), which describe binding targets rather than interactions.
  - **Major**: Phenobarbital and St. John's Wort. Both are enzyme inducers, so exposure to tivozanib may fall; avoid combining them or review the need carefully.
  - **Moderate**: Riociguat and medroxyprogesterone acetate.

Other safety information (warnings and contraindications) was not available; please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN score. There are no clinical trials or publications for endocervical carcinoma, and the mechanistic rationale (anti-angiogenesis) is indirect.

<!-- review:begin eu-lic-20261106-tivozanib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or publications for endocervical carcinoma, and the mechanistic rationale (anti-angiogenesis) is indirect. In addition, the only EU marketing authorization for tivozanib is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-tivozanib-1 -->

**To proceed, the following is needed:**
- A systematic search for clinical and preclinical evidence of tivozanib or other VEGFR inhibitors in cervical and endocervical carcinoma
- Preclinical data (cell line or xenograft models) showing VEGFR pathway dependence in endocervical carcinoma
- Detailed mechanism of action data and SmPC safety information (warnings and contraindications)
- Clarification of the current regulatory status
- A review of whether the predicted indication differs meaningfully from related histologies in the list, since the top predictions are closely related rare gynaecological subtypes

<!-- review:begin eu-lic-20261106-tivozanib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the reason for the cancelled EU authorization and the current regulatory status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-tivozanib-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU marketing authorization for tivozanib is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "the reason for the cancelled EU authorization and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-20 | "Detailed mechanism of action data from the original drug record is not available; the description here comes from target pharmacology data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Fotivda (tivozanib) prescribing information, AVEO Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de77155c-ecf2-4f15-9758-21d271449d83) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Fotivda added as a quotation | Added a sourced section | [Fotivda — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/fotivda-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

